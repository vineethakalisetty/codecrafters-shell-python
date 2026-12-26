from re import sub
import shlex
import sys
import os
import subprocess

def find_executable(name):
    path = os.environ.get("PATH", "")
    for directory in path.split(os.pathsep):
        file_path = os.path.join(directory, name)
        if os.path.isfile(file_path) and os.access(file_path, os.X_OK):
            return file_path
    return None

def main():
    while True:
        command = input("$ ")
        if command == "exit":
            break
        try:
            # using shlex module handle single and double quotes and backslashes
            command_list = shlex.split(command)
        except ValueError:
            print("syntax error: unmatched quote")
            continue
        if command_list[0] == "echo":
            print(" ".join(command_list[1:]))
        elif command_list[0] == "pwd":
            print(os.getcwd())
        elif command_list[0] == "cd":
            path = command_list[1]
            if path == "~":
                path = os.getenv("HOME")
            elif path.startswith("~/"):
                path = os.path.join(os.getenv("HOME"), path[2:])
            if os.path.isdir(path):
                os.chdir(path) 
            else:
                print(f"{command_list[0]}: {command_list[1]}: No such file or directory")
        elif command_list[0] == "type":
            if command[5:] in ["echo", "exit", "type", "pwd"]:
                print(f"{command[5:]} is a shell builtin")
            else:
                executable = find_executable(command[5:])
                if executable:
                    print(f"{command[5:]} is {executable} ")
                else:
                    print(f"{command[5:]}: not found")
        else:
            executable = find_executable(command_list[0])
            if executable:
                output = subprocess.run(command_list, capture_output=True, text=True)
                print(output.stdout, end = "")
            else:
                print(f"{command}: command not found")
            

if __name__ == "__main__":
    main()
