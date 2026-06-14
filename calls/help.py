def help_cmd(args):
    commands = {
        "echo":    "Print text to the terminal",
        "clear":   "Clear the terminal screen",
        "dir":     "List directory contents",
        "ls":      "List directory contents with details",
        "cd":      "Change directory",
        "mkdir":   "Create directories",
        "rm":      "Remove files or directories (-r for recursive)",
        "touch":   "Create empty files",
        "cat":     "Display file contents",
        "mv":      "Move or rename files/directories",
        "cp":      "Copy files/directories (-r for recursive)",
        "pwd":     "Print current working directory",
        "whoami":  "Print current username",
        "write":   "Write text to a file (write <file> <text>)",
        "qlt":     "Open Quilt text editor (qlt [file])",
        "help":    "Show this help message",
        "exit":    "Exit shellOS",
    }

    print("\nAvailable commands:\n")
    for cmd, desc in commands.items():
        print(f"  {cmd:<10} {desc}")
    print()
