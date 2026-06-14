import os
from calls.utils import is_within_sys

def write_cmd(args):
    if len(args) < 2:
        print("write: usage: write <file> <text...>")
        return

    path = args[0]
    content = " ".join(args[1:])

    if not is_within_sys(path):
        print(f"write: {path}: Permission denied")
        return

    try:
        with open(path, 'w') as f:
            f.write(content + "\n")
    except Exception as e:
        print(f"write: {e}")
