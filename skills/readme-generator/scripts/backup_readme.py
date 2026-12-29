"""Copy a README before editing, without following links or replacing a backup."""

import argparse
import os
from pathlib import Path
import stat
import tempfile


def local_file(name):
    if not name or name in {".", ".."} or Path(name).name != name:
        raise argparse.ArgumentTypeError("use a filename in the current directory")
    return Path(name)


def snapshot(path):
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ValueError(f"{path} must be a regular file without links")
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
    with os.fdopen(os.open(path, flags), "rb") as stream:
        if not os.path.samestat(info, os.fstat(stream.fileno())):
            raise ValueError(f"{path} changed while opening")
        return stream.read()


def publish_copy(source, target, original):
    fd, draft = tempfile.mkstemp(dir=target.parent, prefix=".readme-")
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(original)
            stream.flush()
            os.fsync(stream.fileno())
        if snapshot(Path(draft)) != original or snapshot(source) != original:
            raise ValueError("README changed or temporary copy verification failed")
        # Publish the complete file without replacing a concurrent backup.
        os.link(draft, target)
    finally:
        os.unlink(draft)


def backup(source, target):
    if source == target:
        raise ValueError("choose a separate backup filename")
    original = snapshot(source)
    created = False
    if not os.path.lexists(target):
        try:
            publish_copy(source, target, original)
            created = True
        except FileExistsError:
            pass  # Verify the other writer's file below.
    if snapshot(target) != original:
        raise ValueError(f"{target} differs and was preserved. Choose another backup name.")
    if source.samefile(target):
        raise ValueError("source and backup refer to the same file")
    if snapshot(source) != original:
        raise ValueError("README changed during backup. Check both files.")
    return f"Verified copy at {target}" if created else f"Identical backup kept at {target}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=local_file, nargs="?", default="README.md")
    parser.add_argument("--backup", type=local_file, default="README-v1.md")
    args = parser.parse_args()
    try:
        print(backup(args.source, args.backup))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Backup stopped. {error}\n")
