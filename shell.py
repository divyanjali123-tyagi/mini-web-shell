import subprocess
import os

GREEN  = "\033[92m"
BLUE   = "\033[94m"
RED    = "\033[91m"
YELLOW = "\033[93m"
RESET  = "\033[0m"

def get_prompt():
    """Shows current directory in the prompt like a real shell"""
    cwd = os.getcwd()
    return f"{GREEN}myshell{RESET}:{BLUE}{cwd}{RESET}$ "

def handle_builtin(command):
    """
    Built-in commands are handled by the shell itself
    not by the OS — just like real shells (bash, zsh)
    """
    parts = command.strip().split()
    cmd   = parts[0]

    if cmd == "cd":
        if len(parts) < 2:
            os.chdir(os.path.expanduser("~"))
        else:
            try:
                os.chdir(parts[1])
            except FileNotFoundError:
                print(f"{RED}cd: no such directory: {parts[1]}{RESET}")
        return True

    if cmd == "pwd":
        print(os.getcwd())
        return True

    if cmd == "clear" or cmd == "cls":
        os.system("cls" if os.name == "nt" else "clear")
        return True

    if cmd == "help":
        print(f"""
{YELLOW}=== MyShell — Built from scratch in Python ==={RESET}
Built-in commands:
  cd <dir>   — change directory
  pwd        — print current directory
  clear      — clear the screen
  history    — show command history
  help       — show this help message
  exit       — exit the shell

Any other command runs as a system command (like ls, python, etc.)
        """)
        return True

    return False

def run_command(command, history):
    """Run a system command using subprocess"""
    try:
        if command.strip() == "history":
            for i, cmd in enumerate(history, 1):
                print(f"  {i}  {cmd}")
            return

        result = subprocess.run(
            command,
            shell=True,
            text=True
        )

        if result.returncode != 0:
            print(f"{RED}Exit code: {result.returncode}{RESET}")

    except KeyboardInterrupt:
        print()
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}")

def main():
    print(f"""
{GREEN}================================{RESET}
  Welcome to {YELLOW}MyShell{RESET} 🐚
  Type {YELLOW}help{RESET} to see commands
  Type {YELLOW}exit{RESET} to quit
{GREEN}================================{RESET}
    """)

    history = []

    while True:
        try:
            command = input(get_prompt())

            if not command.strip():
                continue

            if command.strip() == "exit":
                print(f"{YELLOW}Goodbye! 👋{RESET}")
                break

            history.append(command.strip())

            if not handle_builtin(command.strip()):
                run_command(command, history)

        except KeyboardInterrupt:
            print(f"\n{YELLOW}(type 'exit' to quit){RESET}")
        except EOFError:
            break

if __name__ == "__main__":
    main()