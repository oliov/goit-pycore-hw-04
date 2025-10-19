import sys

INPUT = 0
USERNAME = 0
DATABASE = 1

def modify_database(args):
    name, phone = args[INPUT] 
    args[DATABASE][name] = phone

def add_contact(*args):
    if len(args[INPUT]) != 2:
        print("Syntax: add Name phone")
        return
    if args[INPUT][USERNAME] in args[DATABASE]:
        print("Contact already exists")
        return
    modify_database(args)
    print("Contact added")

def change_contact(*args):

    if len(args[INPUT]) != 2:
        print("Syntax: change name phone")
        return
    if args[INPUT][USERNAME] in args[DATABASE]:
        modify_database(args)
        print("Contact changed")
    else:
        print("Contact doesn't exist")
    
def show_phone(*args):
    try:
        print(args[DATABASE][args[INPUT][USERNAME]])
    except KeyError:
        print("User not found")
    except Exception as err_msg:
        print(err_msg)
        

def show_all(*args):
    for name, phone in args[DATABASE].items():
        print(f'{name}: {phone}')

def exit_(*args):
    print("Good bye!")
    sys.exit()

def invalid_cmd(*args):
    print('Invalid command')

def parse_input(user_input):
    cmd, *args = user_input.split()
    return cmd.casefold(), *args

def hello(*args):
    print('How can I help you?')

def main():
    contacts = {'test255': 255} #database
    
    # bot's functions dict
    run = {'add': add_contact, 'change': change_contact,
            'phone':show_phone, 'all': show_all, 'exit': exit_,
            'error': invalid_cmd, 'close': exit_, 'hello': hello
    }

    while True:

        # waits for input, parses command and arguments, and runs function
        cmd, *args = parse_input(input("Hello Friend! #: "))
        if cmd in run:
           run[cmd](args, contacts)
        else:
           invalid_cmd()

if __name__ == '__main__':
    main()