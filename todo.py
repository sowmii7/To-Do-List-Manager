from add_file import AddFile
from view_list import ViewList
from edit_file import EditList
from remove_list import RemoveList

should_continue = True

print ("Welcome to the Task List Manager!")


while should_continue:

    user_choice = input("What would you like to do? add list/ remove list/ edit list/ view list/ exit :")

    user_choice = user_choice.lower().replace(" ", "")

    add_file = AddFile()

    if user_choice == "addlist":
        add_file.add_chosen()

    elif user_choice == "viewlist":
        view_list = ViewList()

    elif user_choice == "editlist":
        edit_list = EditList(add_file.LISTS)

    elif user_choice == "removelist":
        remove_list = RemoveList(add_file.LISTS)

    elif user_choice == "exit":
        should_continue = False

    else:
        print("Please enter a valid choice.")










