"""A frozen two-layer PPO critic and its two physical reward components."""

import hashlib
import io
import json
from pathlib import Path
import pickletools
import urllib.request
import zipfile

import atlas
import numpy as np
import torch


REV = "2111a66bf69db028cd2db582aa004d58a735effd"
BASE = f"https://huggingface.co/sb3/ppo-MountainCarContinuous-v0/resolve/{REV}/"
ZIP = "ppo-MountainCarContinuous-v0.zip"
NORM = "vec_normalize.pkl"
HASHES = {ZIP: "893202514403c8bda7e82c24302bb82bd118f6815d25ce8d7e4152b6209ca7db",
          NORM: "28212ce949c825be0e57b5a1daad10c449130f5040de2953f1738509c899d152"}
GAMMA = .9999
COLUMNS = ("arrival_prize", "signed_energy", "normalized_prize", "normalized_energy",
           "steps", "success", "success_in_64", "undiscounted_return")


def acquire(directory):
    directory.mkdir(parents=True, exist_ok=True)
    for name, digest in HASHES.items():
        path = directory/name
        if not path.exists():
            path.write_bytes(urllib.request.urlopen(BASE+name, timeout=45).read())
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Unexpected file content for {name}")


class Agent:
    def __init__(self, directory):
        acquire(directory)
        with zipfile.ZipFile(directory/ZIP) as archive:
            cfg = json.loads(archive.read("data"))
            assert cfg["gamma"] == GAMMA and cfg["n_steps"] == 8 and cfg["use_sde"]
            weights = torch.load(io.BytesIO(archive.read("policy.pth")), weights_only=True, map_location="cpu")
        self.params = {k: v.numpy() for k, v in weights.items()}
        # Read numeric byte strings only, without executing the serialized normalizer.
        ops = list(pickletools.genops((directory/NORM).read_bytes()))
        begin = next(i for i, (_, v, _) in enumerate(ops) if v == "obs_rms")
        end = next(i for i, (_, v, _) in enumerate(ops) if v == "clip_obs")
        arrays = [np.frombuffer(v, "<f8").copy() for op, v, _ in ops[begin:end]
                  if op.name == "SHORT_BINBYTES" and len(v) in (8, 16)]
        assert list(map(len, arrays)) == [2, 2, 1, 1]
        self.obs_mean = arrays[0]
        self.obs_sd = (arrays[1]+1e-8)**.5
        self.reward_sd = float((arrays[3][0]+1e-8)**.5)
        self.exploration_sd = np.exp(self.params["log_std"][:, 0])

    def obs(self, state):
        return np.clip((state-self.obs_mean)/self.obs_sd, -10, 10).astype(np.float32)

    def features(self, state, side="value"):
        z = self.obs(state)
        hs = []
        for i in (0, 2):
            prefix = f"mlp_extractor.{side}_net.{i}"
            z = np.tanh(z @ self.params[prefix+".weight"].T + self.params[prefix+".bias"])
            hs.append(z)
        return hs

    def actor(self, state, noise=None):
        h = self.features(state, "policy")[-1]
        act = (h @ self.params["action_net.weight"].T)[:, 0] + self.params["action_net.bias"][0]
        if noise is not None:
            act += np.einsum("ij,ij->i", h, noise)
        return np.clip(act, -1., 1.)

    def critic(self, state):
        h = self.features(state)[-1]
        return (h @ self.params["value_net.weight"].T)[:, 0] + self.params["value_net.bias"][0]


def evolve(state, action):
    """The environment receives an already clipped action, as in the deployed policy."""
    pos = state[:, 0].astype(float)
    vel = np.clip(state[:, 1]+.0015*action-.0025*np.cos(3*pos), -.07, .07)
    pos = np.clip(pos+vel, -1.2, .6)
    vel = np.where((pos == -1.2) & (vel < 0), 0., vel)
    done = (pos >= .45) & (vel >= 0)
    return np.column_stack((pos, vel)).astype(np.float32), done


def contribution(act, done, sd):
    energy = -.1*act.astype(float)**2
    prize = 100.*done
    charge = np.clip(energy/sd, -10, 10)
    net = np.clip((prize+energy)/sd, -10, 10)
    return np.column_stack((prize, energy, net-charge, charge))


def roll(net, initial, *, horizon=999, stochastic=False, seed=0, mode="actor", reservoir=False):
    rng = np.random.default_rng(seed)
    state = initial.astype(np.float32).copy()
    alive = np.arange(len(state))
    statistics = np.zeros((len(state), len(COLUMNS)))
    sampled = state.copy() if reservoir else None
    noise = None
    for i in range(horizon):
        if not len(alive):
            break
        if reservoir:
            replace = rng.random(len(alive)) < 1/(i+1)
            sampled[alive[replace]] = state[alive[replace]]
        current = state[alive]
        if mode == "actor":
            if stochastic and i % 8 == 0:
                noise = rng.normal(size=(len(alive), 64)).astype(np.float32) * net.exploration_sd
            action = net.actor(current, noise)
        else:
            action = np.full(len(current), {"coast": 0, "left": -1, "right": 1}[mode], np.float32)
        later, done = evolve(current, action)
        statistics[alive, :4] += GAMMA**i*contribution(action, done, net.reward_sd)
        statistics[alive, 4] += 1
        statistics[alive, 5] += done
        statistics[alive, 7] += 100.*done-.1*action.astype(float)**2
        if i < 64:
            statistics[alive, 6] += done
        state[alive] = later
        alive = alive[~done]
        if noise is not None:
            noise = noise[~done]
    return statistics, state, sampled


def starts(net, wide, typical, seed):
    rng = np.random.default_rng(seed)
    field = rng.uniform([-1.18, -.068], [.44, .068], (wide, 2)).astype(np.float32)
    reset = np.column_stack((rng.uniform(-.6, -.4, typical), np.zeros(typical))).astype(np.float32)
    _, _, occupied = roll(net, reset, reservoir=True, seed=seed+47)
    return np.vstack((field, occupied)), np.array(["field"]*wide+["occupied"]*typical)


def cash(net, states, repeats, seed, stochastic):
    total = np.zeros((len(states), len(COLUMNS)))
    sq = np.zeros_like(total)
    for k in range(repeats):
        v = roll(net, states, stochastic=stochastic, seed=seed+k)[0]
        total += v
        sq += v*v
    mean = total/repeats
    se = np.sqrt(np.maximum(0., sq/repeats-mean**2)/max(repeats-1, 1))
    return mean, se


def gym_check(net, seed=351102):
    import gymnasium as gym
    env = gym.make("MountainCarContinuous-v0")
    start, _ = env.reset(seed=seed)
    truth, state, reward_norm = 0., start[None].copy(), 0.
    errors = []
    for i in range(999):
        act = net.actor(state)
        observation, reward, term, trunc, _ = env.step(act)
        simulated, done = evolve(state, act)
        errors.append(float(np.max(abs(observation-simulated[0]))))
        assert term == bool(done[0]) and abs(reward-float(contribution(act, done, net.reward_sd)[0, :2].sum())) < 1e-6
        state = observation[None].copy()
        truth += reward
        reward_norm += GAMMA**i*np.clip(reward/net.reward_sd, -10, 10)
        if term or trunc:
            break
    env.close()
    replay = roll(net, start[None])[0][0]
    assert max(errors) < 2e-6 and abs(replay[2:4].sum()-reward_norm) < .006
    return dict(gymnasium_version=gym.__version__, one_step_max_error=max(errors),
                ordinary_undiscounted_return=truth, closed_loop_normalized_difference=abs(replay[2:4].sum()-reward_norm),
                steps=i+1)
