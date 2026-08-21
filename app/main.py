import sys


def main():
    # TODO: Uncomment the code below to pass the first stag
    while True:
        sys.stdout.write("$ ")

    #Wait for user input
        command = input()
        if command == "exit":
            break
        print(f"{command}: command not found")
        

if __name__ == "__main__":
    main()
