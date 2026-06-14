import os
import shutil
from calls.utils import is_within_sys

def rm(args):
    if not args:
        print("rm: missing operand")
        return
    
    recursive = False
    paths = args
    if "-r" in args:
        recursive = True
        paths = [p for p in args if p != "-r"]
        
    for path in paths:
        if not is_within_sys(path):
            print(f"rm: {path}: Permission denied")
            continue
        try:
            if os.path.isdir(path):
                if recursive:
                    shutil.rmtree(path)
                else:
                    print(f"rm: cannot remove '{path}': Is a directory")
            else:
                os.remove(path)
        except FileNotFoundError:
            print(f"rm: cannot remove '{path}': No such file or directory")
        except Exception as e:
            print(f"rm: {e}")
