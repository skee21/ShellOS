import os
from calls.utils import is_within_sys

def dir_cmd(args):
    path = args[0] if args else "."
    
    if not is_within_sys(path):
        print(f"dir: {path}: Permission denied")
        return

    try:
        items = os.listdir(path)
        for item in sorted(items):
            print(item)
    except FileNotFoundError:
        print(f"dir: {path}: No such file or directory")
    except NotADirectoryError:
        print(f"dir: {path}: Not a directory")