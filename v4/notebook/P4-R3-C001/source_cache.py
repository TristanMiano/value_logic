"""Read pinned primary-source bytes, with a temporary cache outside version control."""

import hashlib
import tempfile
import time
import urllib.request
from pathlib import Path


def read_source(name, url, sha256, *, byte_range=None, user_agent=None):
    cache = Path(tempfile.gettempdir()) / "value_logic_w3_c001"
    cache.mkdir(exist_ok=True)
    path = cache / name
    try:
        data = path.read_bytes()
    except (FileNotFoundError, PermissionError):
        # The name may still be absent or in the middle of a Windows replacement.
        pass
    else:
        if hashlib.sha256(data).hexdigest() == sha256:
            return data
    request = urllib.request.Request(url)
    if user_agent:
        request.add_header("User-Agent", user_agent)
    if byte_range:
        start, end, total = byte_range
        request.add_header("Range", f"bytes={start}-{end}")
    with urllib.request.urlopen(request, timeout=45) as response:
        if byte_range:
            if response.headers.get("Content-Range") != f"bytes {start}-{end}/{total}":
                raise ValueError(f"server omitted the requested byte range: {name}")
            data = response.read(end-start+2)
        else:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != sha256:
        raise ValueError(f"source bytes differ from the recorded version: {name}")
    partial = tempfile.NamedTemporaryFile(dir=cache, delete=False)
    staging = Path(partial.name)
    try:
        with partial:
            partial.write(data)
        for attempt in range(7):
            try:
                staging.replace(path)
                break
            except PermissionError:
                # Other Windows readers can briefly block replacing the file.
                if attempt == 6:
                    raise
                time.sleep(0.01 * 2**attempt)
    finally:
        staging.unlink(missing_ok=True)
    return data
