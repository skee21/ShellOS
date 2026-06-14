import json
import os
from calls import echo
from calls.welcome import setup, login
from calls.clear import clear
from calls.dir import dir_cmd
from calls.cd import cd
from calls.mkdir import mkdir
from calls.rm import rm
from calls.touch import touch
from calls.cat import cat
from calls.mv import mv
from calls.cp import cp
from calls.pwd import pwd
from calls.whoami import whoami
from calls.help import help_cmd
from calls.write import write_cmd
from calls.ls import ls
from calls.qlt import qlt
from calls.utils import get_relative_cwd

cmds = {
    "echo": echo,
    "clear": clear,
    "dir": dir_cmd,
    "ls": ls,
    "cd": cd,
    "mkdir": mkdir,
    "rm": rm,
    "touch": touch,
    "cat": cat,
    "mv": mv,
    "cp": cp,
    "pwd": pwd,
    "whoami": whoami,
    "help": help_cmd,
    "write": write_cmd,
    "qlt": qlt,
}

USER_CONFIG = os.path.join(os.path.dirname(__file__), 'calls', 'user.json')

def init_config():
    default_data = {
        "user": "",
        "pswd": "",
        "name": ""
    }
    with open(USER_CONFIG, 'w') as file:
        json.dump(default_data, file, indent=4)
    return default_data

def main():
    try:
        with open(USER_CONFIG, 'r') as file:
            data = json.load(file)
    except FileNotFoundError:
        data = init_config()

    if data["user"] == "" and data["pswd"] == "":
        setup()
    else:
        login(data)

    whoami._username = data["name"]

    sys_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), 'sys'))
    if not os.path.exists(sys_dir):
        os.makedirs(sys_dir)
    os.chdir(sys_dir)

    while True:
        try:
            cwd_display = get_relative_cwd()
            user_input = input(f"shellOS-{data['name'][0:4]}:{cwd_display}$ ").strip()

            if not user_input:
                continue

            parts = user_input.split()
            cmd_name = parts[0]
            args = parts[1:]

            if cmd_name == "exit":
                break

            if cmd_name in cmds:
                cmds[cmd_name](args)
            else:
                print(f"{cmd_name}: command not found")

        except KeyboardInterrupt:
            print()
            break
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()