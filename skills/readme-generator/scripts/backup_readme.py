"""Copy a README before editing, without following links or replacing a backup."""

import argparse
import os
from pathlib import Path
import stat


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


def backup(source, target):
    if source == target:
        raise ValueError("choose a separate backup filename")
    original = snapshot(source)
    try:
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0)
        fd = os.open(target, flags, 0o600)
    except FileExistsError:
        if snapshot(target) != original:
            raise ValueError(f"{target} differs and was preserved. Choose another backup name.")
        if source.samefile(target):
            raise ValueError("source and backup refer to the same file")
        return f"Identical backup kept at {target}"
    with os.fdopen(fd, "wb") as stream:
        stream.write(original)
    if snapshot(target) != original or snapshot(source) != original:
        raise ValueError("README changed or backup verification failed. Check both files.")
    return f"Verified copy at {target}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=local_file, nargs="?", default="README.md")
    parser.add_argument("--backup", type=local_file, default="README-v1.md")
    args = parser.parse_args()
    try:
        print(backup(args.source, args.backup))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Backup stopped. {error}\n")
