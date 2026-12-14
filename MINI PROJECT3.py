

print("=====================================================")
print("           SMART LOST & FOUND TRACKER                ")
print("=====================================================")

lost_items = []
found_items = []

while True:

    print("1. Report Lost Item")
    print("2. Report Found Item")
    print("3. Search for Item")
    print("4. View Lost Items")
    print("5. View Found Items")
    print("6. Remove Returned Item")
    print("7. View Reports")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    # OPTION 1: REPORT LOST ITEM
    if choice == "1":

        item_name = input("Enter item name: ").title()
        category = input("Enter category: ").title()
        description = input("Enter description: ")
        location = input("Enter lost location: ").title()
        date = input("Enter lost date: ")
        student_name = input("Enter student name: ").title()

        item = [item_name, category, description, location, date, student_name]
        lost_items.append(item)

        print("Lost item reported successfully!")

    # OPTION 2: REPORT FOUND ITEM
    elif choice == "2":

        item_name = input("Enter item name: ").title()
        category = input("Enter category: ").title()
        description = input("Enter description: ")
        location = input("Enter found location: ").title()
        date = input("Enter found date: ")
        student_name = input("Enter student name: ").title()

        item = [item_name, category, description, location, date, student_name]
        found_items.append(item)

        print("Found item reported successfully!")

    # OPTION 3: SEARCH FOR ITEM
    elif choice == "3":

        search_name = input("Enter item name to search: ").title()

        found = False

        for item in lost_items:
            if search_name == item[0]:
                print("Item found in Lost Items:", item)
                found = True

        for item in found_items:
            if search_name == item[0]:
                print("Item found in Found Items:", item)
                found = True

        if found == False:
            print("Item not found!")

    # OPTION 4: VIEW LOST ITEMS
    elif choice == "4":

        if len(lost_items) == 0:
            print("No lost items reported yet!")

        else:
            print("\nAll Lost Items:")
            for item in lost_items:
                print(item)

    # OPTION 5: VIEW FOUND ITEMS
    elif choice == "5":

        if len(found_items) == 0:
            print("No found items reported yet!")

        else:
            print("\nAll Found Items:")
            for item in found_items:
                print(item)

    # OPTION 6: REMOVE RETURNED ITEM
    elif choice == "6":

        remove_name = input("Enter returned item name: ").title()

        removed = False

        for item in lost_items:
            if remove_name == item[0]:
                lost_items.remove(item)
                removed = True
                print("Item removed successfully!")
                break

        if removed == False:
            print("Item not found in lost items!")

    # OPTION 7: VIEW REPORTS
    elif choice == "7":

        print("\n========== PROJECT REPORT ==========")

        print("Total Lost Items:", len(lost_items))
        print("Total Found Items:", len(found_items))

        print("Total Reports:", len(lost_items) + len(found_items))

        if len(lost_items) > 0:
            print("Latest Lost Item:", lost_items[-1])

        if len(found_items) > 0:
            print("Latest Found Item:", found_items[-1])

        print("====================================")

    # OPTION 8: EXIT
    elif choice == "8":

        print("Thank you for using Smart Lost & Found Tracker!")
        break

    else:
        print("Invalid choice! Please enter a number from 1 to 8.")
