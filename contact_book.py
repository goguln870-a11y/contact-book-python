print("===contact book===")
print("1.add contects")
print("2.view contacts")
print("3.search contects")
print("4.delete contects")
print("5.exit")

contacts = {}
while True:
    choose = int(input("enter your choice : "))
    print("your choice is : ",choose)
    if choose == 1:
        name = input("enter contect name : ")
        phone = input("enter contect number : ")
        email = input("enter contect mail : ")
        contacts[name] = {
            "phone": phone,
            "email": email
        }

        print("Your contact added successfully..")
        
    elif choose == 2:
        print("\n===your contects===")
        if contacts:
            for name,details in contacts.items():
                print("name : ",name)
                print("phone : ",details["phone"])
                print("email : ",details["email"])
                print("-----------")
        else:
            print("your contact book is empty..")
    elif choose == 3:
        search_name = input("enter contacts name to search : ")
        if search_name in contacts:
            print("\n===contact found===")
            print("name : ",search_name)
            print("phone : ",contacts[search_name]["phone"])
            print("email : ",contacts[search_name]["email"])
        else:
            print("contact not found..")
    elif choose == 4:
        delete_name = input("enter contact name to delete : ")
        if delete_name in contacts:
            del contacts[delete_name]
            print("contact deleted successfully..")
        else:
            print("contact not found..")
    elif choose == 5:
        print("..thank you for using our contact book..")
        break
    else:
        print("invalid choice..please choose between 1 to 5.")