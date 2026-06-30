from my_sqlite import init_db, add_users, get_users, get_id, get_id_row, update_id_row, delete_id_row
from prompt_toolkit import prompt as pt_prompt

init_db() #initialize once program runs

users_list = []

menu_enabled = True

def edit_with_default(prompt_text, default_value):
    default = "" if default_value is None else str(default_value)
    return pt_prompt(f"{prompt_text}", default=default) # use empty default when value is None

while menu_enabled:
    print(
        "\n 1. Record New User"
        "\n 2. Show New Users"
        "\n 3. Add New Users to DataBase"
        "\n 4. Update a Users Profile"
        "\n 5. Delete a Users Profile"
        "\n 6. Show DataBase"
        "\n 7. Exit"
    )
    menu_choice = input("\nSelect option: ")

    if menu_choice not in {"1","2","3","4","5","6","7"}:
        print("\nInvalid option! Select an option from 1 - 7")
        continue

    if menu_choice == '1':
        user_dict = {
            "Name": input("\nName:"),
            "Date_of_Birth": input("Date of Birth:"),
            "Email": input("Email:")
        }
        users_list.append(user_dict)
        print(f"\nNew User: {user_dict.get("Name")!r} recorded")
        continue

    if menu_choice == '2':
        if len(users_list) == 0: # OR 'if not users_list:'
            print("\nNo New Users have been recorded in this session, Select option 1 to record a New user")
        else:
            print()
            for user in users_list:
                print(user)
        continue

    if menu_choice == '3':
        if not users_list: # OR 'if len(users_list) == 0:'
            print("\nFailed to update my_DataBase.db, No New Users Found")
        else:
            print()
            for user in users_list:
                add_users(user)
                print(f"successfully added {user.get("Name")!r} to my_DataBase.db")
        continue

    if menu_choice == '4':
        get_user_id = get_id()
        user_id = int(input("\nEnter The Users ID: "))
        if user_id in get_user_id:
            match_id = get_id_row(user_id) # call the function after verifying the user_id exists if not we will get a NoneType error when trying to access the dict keys
            print("Found match for:",match_id.get("Name"),"ID:",match_id.get("id"))
            print("\nEdit the Users data, or press enter to continue")
            new_data = {
            "Name": edit_with_default("\nName: ", match_id.get("Name")),
            "Date_of_Birth": edit_with_default("Date of Birth: ", match_id.get("Date_of_Birth")),
            "Email": edit_with_default("Email: ", match_id.get("Email"))
            }
            update_id_row(user_id, new_data)
            print(f"\nUpdated User: {new_data.get("Name")!r}")
        else:
            print("\nUser ID not found")
        continue

    if menu_choice == '5':
        get_user_id = get_id()
        user_id = int(input("\nEnter The Users ID: "))
        if user_id in get_user_id:
            match_id = get_id_row(user_id)
            print("Found match for:",match_id.get("Name"),"ID:",match_id.get("id"))
            delete_confirm = input("\nAre you sure you want to delete this user? (Y/N): ") # allows the user to inadvertedly confirm using shift + y as an extra precaution
            if delete_confirm == 'Y':
                delete_id_row(user_id)
                print(f"\nDeleted User: {match_id.get("Name")!r}")
            else:
                print("\nUser not deleted")
        else:
            print("\nUser ID not found")
        continue

    if menu_choice == '6':
        all_users = get_users()
        if len(all_users) == 0: # now we can use len(args) to check the lenght of 'get_Users() -> List'
            print("\nNo Users have been added to my_DataBase.db")
        else:
            print()
            for user in all_users:
                print(user)
        continue

    if menu_choice == '7':
        menu_enabled = False

else:
    print("exiting...")
