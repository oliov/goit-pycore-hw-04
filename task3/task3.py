from colorama import Fore, init
import sys
from pathlib import Path

def print_filesystem_structure(path, counter=0):

    # adds space based on recurse nesting
    def add_space():
        print(' ' * counter, end='')
    
    try:
        init(autoreset=True) # for colorama color autoreset
        root = Path(path)
        print(Fore.BLUE + f'{root.name}') 
        
        for i in root.iterdir():
            if i.is_file():
                add_space() 
                print(Fore.YELLOW + f'└{i.name}')

            if i.is_dir():
                add_space()
                print(Fore.BLUE + '└', end='')
                print_filesystem_structure(i, counter+1) # calls self with added nesting counter

    except Exception as err_msg:
        print(err_msg)

def main():
    print_filesystem_structure(sys.argv[1])

if __name__ == '__main__':
    main()