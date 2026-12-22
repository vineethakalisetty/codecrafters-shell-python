from re import sub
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

def is_single_quotes(text): 
    text_list = text.split("'")
    if "" in text_list:
        text_list = [x for x in text_list if x != ""] 
        len_text_list = len(text_list)
        text_list = [s for s in text_list if s.strip()]
        if len_text_list == len(text_list):
            print("".join(text_list))
        else:
            print(" ".join(text_list))
    else:
        noquote_list = text.split(" ")
        if "" in noquote_list:
            noquote_list = [x for x in noquote_list if x != ""]     
        print(" ".join(noquote_list))
       


def main():
    while True:
        command = input("$ ")
        if command == "exit":
            break
        command_list = command.split(" ")
        if command_list[0] == "echo":
            is_single_quotes(command[5:])
            # print(" ".join(command_list[1:]))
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
