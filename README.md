# ShellOS

ShellOS is an emulated shell environment written in Python that mimics basic operating system utilities and system calls. It provides a sandboxed environment where all user actions, file creations, and navigation are strictly confined to a dedicated system directory.

## Project Structure

* `main.py`: The entry point of the application. It initializes the environment, manages authentication, and hosts the command shell loop.
* `calls/`: A directory containing individual Python modules, each implementing a specific shell command.
  * `calls/utils.py`: Utility functions containing path validation logic and directory helpers.
  * `calls/qlt/`: Package directory hosting the custom text editor, Quilt.
* `sys/`: The sandboxed user workspace where files and subdirectories are created and navigated.

## Key Features

### Sandbox Boundary
The application implements strict path traversal checks. The shell root is locked to the `sys` directory. Users cannot escape this workspace using commands like `cd ..` or by referencing paths outside `sys` (e.g. `dir C:\Windows` or `mkdir ../test`). Attempting to do so returns a permission denied error.

### Available Commands
* `cd` - Change directory (defaults to the `sys` root if no arguments are provided).
* `dir` - List files and directories in the current folder.
* `ls` - Detailed list of files and directories, showing file sizes and directory indicators.
* `mkdir` - Create one or more new directories.
* `rm` - Delete files or directories (supports recursive deletion using the `-r` flag).
* `touch` - Create empty files or update file modification times.
* `cat` - View file contents.
* `cp` - Copy files and directories (supports recursive copying using the `-r` flag).
* `mv` - Rename files and directories.
* `pwd` - Print the current working directory relative to the sandbox root.
* `whoami` - Display the currently logged-in user name.
* `write` - Write text content directly to a file from the shell line.
* `clear` - Clear the terminal screen.
* `echo` - Print text to the terminal.
* `help` - Show descriptions of all registered commands.
* `exit` - Terminate the shell session.
* `qlt` - Opens a blank or any writable file in the **Quilt** Text Editor

### Quilt Text Editor (`qlt`)
Quilt is an interactive, line-based text editor built into ShellOS.
* Invocation: Run `qlt` to open a blank buffer, or `qlt <filename>` to open an existing file (must be UTF-8 text).
* Commands: Editor commands start with a tilde (`~`):
  * `~save` - Save changes (asks for filename confirmation).
  * `~exit` - Exit Quilt (prompts if there are unsaved changes).
  * `~del` - Delete the line at the current cursor.
  * `~del <n>` - Delete line number `n`.
  * `~edit <n>` - Modify the content of line `n`.
  * `~start` - Move the cursor to the first line.
  * `~end` - Move the cursor to the last line.
  * `~line <n>` - Move the cursor to line number `n`.
  * `~clear` - Clear the entire buffer.
  * `~help` - Display the built-in help guide.
* Standard Input: Any input that does not start with `~` is inserted as a new line at the cursor position.

## Getting Started

### Prerequisites
* Python 3.x

### Run the Application
1. Execute the main program:
   ```bash
   python main.py
   ```
2. For first-time runs, you will be prompted to set up a username and password.
3. On subsequent runs, log in using the credentials configured during setup.
