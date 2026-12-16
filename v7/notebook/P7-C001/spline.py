"""Check the four-by-four architecture on all switch states and both nuisance panels."""
import numpy as np
from spare import panels
from dispatcher import net


def weights():
    # Count the negative signs and implement a piecewise linear alternating spline.
    a=np.zeros((4,12),np.float32)
    a[:,:4]=-.5
    return (a,np.arange(2,-2,-1,dtype=np.float32),
            np.eye(4,dtype=np.float32),np.zeros(4,np.float32),
            np.array([[-1,2,-2,2]],np.float32),np.ones(1,np.float32))


if __name__=="__main__":
    import torch
    torch.set_num_threads(1)
    rule=net(torch,4,12)
    with torch.no_grad():
        for p,w in zip(rule.parameters(),weights(),strict=True):
            p.copy_(torch.as_tensor(w))
        for case in ("raw","blind","cue"):
            x,y,_=panels(case,4)
            np.testing.assert_array_equal(rule(torch.Tensor(x)).numpy().ravel(),y)
    print("exact four-unit controller verified")
