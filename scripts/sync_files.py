"""File operations for the optional project synchronizer. No model and no shell."""
import hashlib
import json
import os
import stat
import tempfile
from pathlib import Path


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def plain(path):
    for part in [path, *path.parents]:
        require(part.name != '..' and not part.is_symlink(), f'Unsafe path: {part}')
        if part.exists():
            attr = getattr(part.lstat(), 'st_file_attributes', 0)
            require(not attr & 1024, f'Reparse point: {part}')
    return path


def blob(path):
    plain(path)
    if not path.exists():
        return None
    require(path.is_file() and path.stat().st_nlink == 1, f'Not a regular single file: {path}')
    return path.read_bytes()


def digest(data):
    return hashlib.sha256(data).hexdigest() if data is not None else None


def encode(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode()


def replace(path, data, previous):
    require(blob(path) == previous, f'Changed: {path}')
    if data is None:  # removal of an obsolete managed file during an upgrade
        path.unlink()
        return
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        try:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        except BaseException:
            f.close()
            temp.unlink()
            raise
    try:
        if previous is not None:
            temp.chmod(stat.S_IMODE(path.stat().st_mode))
        require(blob(path) == previous, f'Changed: {path}')
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def apply(root, old, new, check):
    marker = root / '.wkm-syncing'
    keys = [k for k in new if old[k] != new[k]]
    if not keys:
        return
    require(not Path(tempfile.gettempdir()).resolve().is_relative_to(root), 'Backup must be external')
    backup = Path(tempfile.mkdtemp(prefix='wkm-before-'))
    print('Local recovery:', backup, flush=True)
    (backup / 'changes.json').write_bytes(encode(
        {k: [digest(old[k]), digest(new[k])] for k in keys}))
    for key in keys:
        if old[key] is not None:
            p = backup / 'before' / key
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(old[key])
            require(blob(p) == old[key], 'Backup readback failed')
    done, made = [], []
    with marker.open('x', encoding='utf8') as f:
        f.write(str(backup))
    try:
        for key in keys:
            p = plain(root / key)
            for parent in reversed(p.parents):
                if not parent.exists():
                    parent.mkdir()
                    made.append(parent)
            done.append(key)
            replace(p, new[key], old[key])
        check()
    except BaseException:
        for key in reversed(done):
            p = root / key
            if blob(p) == old[key]:
                continue
            require(blob(p) == new[key], f'Rollback conflict: {key}')
            if old[key] is None:
                p.unlink()
            else:
                replace(p, old[key], new[key])
            require(blob(p) == old[key], f'Rollback verification failed: {key}')
        for p in reversed(made):
            p.rmdir()
        marker.unlink()
        raise
    marker.unlink()
