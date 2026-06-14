import os
from calls.utils import is_within_sys

def touch(args):
    if not args:
        print("touch: missing file operand")
        return

    for path in args:
        if not is_within_sys(path):
            print(f"touch: {path}: Permission denied")
            continue
        try:
            parent = os.path.dirname(os.path.abspath(path))
            if not is_within_sys(parent):
                print(f"touch: {path}: Permission denied")
                continue
            with open(path, 'a'):
                os.utime(path, None)
        except Exception as e:
            print(f"touch: {e}")
