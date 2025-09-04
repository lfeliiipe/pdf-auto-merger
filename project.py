VALID_OPTIONS = ["1", "2"]

def main():
    print("Choose an option")
    print("1 - Merge pdfs from a list of file paths")
    print("2 - Merge pdfs from a directory")
    option = input("Option >> ")
    if is_valid_option(option):
        print("You chose wisely " + option)
    else:
        print("You chose poorly " + option)


def is_valid_option(option):
    return option in VALID_OPTIONS


if __name__ == "__main__":
    main()