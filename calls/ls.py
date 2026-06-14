import os
from calls.utils import is_within_sys

def format_size(size):
    if size < 1024:
        return f"{size} B"
    elif size < 1024 * 1024:
        return f"{size / 1024:.1f} KB"
    else:
        return f"{size / (1024 * 1024):.1f} MB"

def ls(args):
    path = args[0] if args else "."

    if not is_within_sys(path):
        print(f"ls: {path}: Permission denied")
        return

    try:
        items = os.listdir(path)
        if not items:
            return
        for item in sorted(items):
            full = os.path.join(path, item)
            if os.path.isdir(full):
                print(f"  {'DIR':<6} {item}/")
            else:
                size = format_size(os.path.getsize(full))
                print(f"  {'FILE':<6} {item:<30} {size}")
    except FileNotFoundError:
        print(f"ls: {path}: No such file or directory")
    except NotADirectoryError:
        print(f"ls: {path}: Not a directory")
