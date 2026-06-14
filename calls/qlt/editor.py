import os
from calls.utils import is_within_sys

COMMANDS_BAR = "  ~save  ~exit  ~del [n]  ~edit <n>  ~start  ~end  ~line <n>  ~clear  ~help"

class QuiltEditor:
    def __init__(self, filename=None):
        self.lines = []
        self.filename = filename
        self.cursor = 0
        self.modified = False
        self.running = True
        self.message = ""

    def load(self):
        if self.filename and os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    self.lines = f.read().splitlines()
                self.cursor = len(self.lines)
            except UnicodeDecodeError:
                self.message = "Cannot open: file is not valid UTF-8 text"
                self.running = False
            except Exception as e:
                self.message = f"Cannot open: {e}"
                self.running = False

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def display(self):
        self.clear_screen()

        name = self.filename if self.filename else '[untitled]'
        mod = ' [modified]' if self.modified else ''
        print(f"  Quilt \u2014 {name}{mod}")
        print(f"  {'─' * 56}")

        view_size = 20
        start = max(0, self.cursor - view_size // 2)
        end = min(len(self.lines), start + view_size)
        if end - start < view_size:
            start = max(0, end - view_size)

        if start > 0:
            print(f"       \u250a ... ({start} lines above)")

        for i in range(start, end):
            marker = '\u25b6' if i == self.cursor else ' '
            print(f" {marker} {i+1:>4} \u2502 {self.lines[i]}")

        if self.cursor >= len(self.lines):
            print(f" \u25b6 {len(self.lines)+1:>4} \u2502 ")

        if end < len(self.lines):
            print(f"       \u250a ... ({len(self.lines) - end} lines below)")

        print(f"  {'─' * 56}")
        print(COMMANDS_BAR)

        if self.message:
            print(f"\n  {self.message}")
            self.message = ""

        print()

    def run(self):
        self.load()
        if not self.running:
            if self.message:
                print(self.message)
            return

        while self.running:
            self.display()
            try:
                user_input = input("  qlt> ")
            except (KeyboardInterrupt, EOFError):
                self.running = False
                break

            if user_input.startswith('~'):
                self.handle_command(user_input)
            else:
                self.insert_line(user_input)

        self.clear_screen()

    def insert_line(self, text):
        self.lines.insert(self.cursor, text)
        self.cursor += 1
        self.modified = True

    def handle_command(self, cmd):
        parts = cmd.strip().split()
        action = parts[0].lower()

        if action == '~exit':
            if self.modified:
                try:
                    confirm = input("  Unsaved changes. Exit anyway? (y/n): ")
                    if confirm.lower() != 'y':
                        return
                except (KeyboardInterrupt, EOFError):
                    return
            self.running = False

        elif action == '~save':
            self.save()

        elif action == '~del':
            self.delete_line(parts)

        elif action == '~edit':
            self.edit_line(parts)

        elif action == '~start':
            self.cursor = 0

        elif action == '~end':
            self.cursor = len(self.lines)

        elif action == '~line':
            self.goto_line(parts)

        elif action == '~clear':
            try:
                confirm = input("  Clear all content? (y/n): ")
                if confirm.lower() == 'y':
                    self.lines = []
                    self.cursor = 0
                    self.modified = True
            except (KeyboardInterrupt, EOFError):
                pass

        elif action == '~help':
            self.show_help()

        else:
            self.message = f"Unknown command: {action}"

    def delete_line(self, parts):
        if len(parts) > 1:
            try:
                n = int(parts[1]) - 1
                if 0 <= n < len(self.lines):
                    self.lines.pop(n)
                    if self.cursor > len(self.lines):
                        self.cursor = len(self.lines)
                    self.modified = True
                else:
                    self.message = f"Line {n+1} out of range"
            except ValueError:
                self.message = "Invalid line number"
        elif self.lines:
            idx = min(self.cursor, len(self.lines) - 1)
            self.lines.pop(idx)
            if self.cursor > len(self.lines):
                self.cursor = len(self.lines)
            self.modified = True
        else:
            self.message = "Nothing to delete"

    def edit_line(self, parts):
        if len(parts) < 2:
            self.message = "Usage: ~edit <line_number>"
            return
        try:
            n = int(parts[1]) - 1
            if 0 <= n < len(self.lines):
                self.display()
                try:
                    new_text = input(f"  edit line {n+1}> ")
                    self.lines[n] = new_text
                    self.modified = True
                except (KeyboardInterrupt, EOFError):
                    pass
            else:
                self.message = f"Line {n+1} out of range"
        except ValueError:
            self.message = "Invalid line number"

    def goto_line(self, parts):
        if len(parts) < 2:
            self.message = "Usage: ~line <number>"
            return
        try:
            n = int(parts[1]) - 1
            if 0 <= n <= len(self.lines):
                self.cursor = n
            else:
                self.message = f"Line {n+1} out of range"
        except ValueError:
            self.message = "Invalid line number"

    def save(self):
        current = self.filename if self.filename else ''
        try:
            if current:
                prompt_name = input(f"  Save as [{current}]: ").strip()
            else:
                prompt_name = input("  Save as: ").strip()
        except (KeyboardInterrupt, EOFError):
            return

        if prompt_name:
            self.filename = prompt_name
        elif not self.filename:
            self.message = "No filename provided"
            return

        if not is_within_sys(self.filename):
            self.message = f"{self.filename}: Permission denied"
            self.filename = current if current else None
            return

        try:
            content = '\n'.join(self.lines)
            if self.lines:
                content += '\n'
            with open(self.filename, 'w', encoding='utf-8') as f:
                f.write(content)
            self.modified = False
            self.message = f"Saved to {self.filename}"
        except Exception as e:
            self.message = f"Error saving: {e}"

    def show_help(self):
        self.clear_screen()
        print("  Quilt \u2014 Help")
        print(f"  {'─' * 40}")
        print("  ~save         Save the file")
        print("  ~exit         Exit the editor")
        print("  ~del          Delete line at cursor")
        print("  ~del <n>      Delete line n")
        print("  ~edit <n>     Replace line n")
        print("  ~start        Jump to first line")
        print("  ~end          Jump to last line")
        print("  ~line <n>     Jump to line n")
        print("  ~clear        Clear all content")
        print("  ~help         Show this help")
        print(f"  {'─' * 40}")
        print("  Any other input inserts a new line")
        print("  at the cursor position (\u25b6).")
        print()
        try:
            input("  Press Enter to return...")
        except (KeyboardInterrupt, EOFError):
            pass
