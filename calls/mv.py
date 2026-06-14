import os
import shutil
from calls.utils import is_within_sys

def mv(args):
    if len(args) < 2:
        print("mv: missing destination operand")
        return

    src = args[0]
    dest = args[1]

    if not is_within_sys(src):
        print(f"mv: {src}: Permission denied")
        return
    if not is_within_sys(dest):
        print(f"mv: {dest}: Permission denied")
        return

    try:
        shutil.move(src, dest)
    except FileNotFoundError:
        print(f"mv: cannot move '{src}': No such file or directory")
    except Exception as e:
        print(f"mv: {e}")
