def find_acronym():
    look_up = input("What software acronym would you like to look up?\n")

    found = False
    try:
        with open('acronyms.txt') as file:
            for line in file:
                if look_up in line:
                    print(line)
                    found = True
                    break

        if not found:
            print('The acronym does not exist')
    except FileNotFoundError as e:
        print('File not found')

def add_acronym():
    # Ask the user what acronym they want to add
    acronym = input("What acr`onym do you want to add?\n")

    # Then ask the user for the definition
    definiton = input("What is the definiton?\n")

    # Open the file
    with open('acronyms.txt', 'a') as file:
        # Write the new acronym and definition
        file.write(acronym + ' - ' + definiton)

def main():
    # Ask the user if they want to find or add
    choice = input('Do you want to find(F) or add(A) an acronym?\n')
    if choice == "F":
        find_acronym()
    elif choice == "A":
        add_acronym()

main()