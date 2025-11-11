# Ask the user what acronym they want to add
acronym = input("What acronym do you want to add?\n")

# Then ask the user for the definition
definiton = input("What is the definiton?\n")

# Open the file
with open('acronyms.txt', 'a') as file:
    # Write the new acronym and definition
    file.write(acronym + ' - ' + definiton)