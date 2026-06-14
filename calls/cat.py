import os
from calls.utils import is_within_sys

def cat(args):
    if not args:
        print("cat: missing file operand")
        return

    for path in args:
        if not is_within_sys(path):
            print(f"cat: {path}: Permission denied")
            continue
        try:
            if os.path.isdir(path):
                print(f"cat: {path}: Is a directory")
                continue
            with open(path, 'r') as f:
                print(f.read(), end='')
        except FileNotFoundError:
            print(f"cat: {path}: No such file or directory")
        except Exception as e:
            print(f"cat: {e}")
