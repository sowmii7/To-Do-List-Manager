import datetime as dt
from storage import save_list

class EditList():
    def __init__(self, lists):


        self.LISTS = lists

        change_choice = input("Which one would you like to change to  title / tasks:  ")
        user_date = input("Please enter the date like(YYYY-MM-DD):  ")

        found = False

        for item in self.LISTS:
            if item["date"] == user_date:
                found = True


                if change_choice == "title":
                    placeholder = input("Mention the change: ")
                    item["title"] = placeholder

                elif change_choice == "tasks":
                    new_tasks = input("Enter the new tasks separated by commas: ")
                    item["task"] = [ t.strip() for t in new_tasks.split(",")]

                else:
                    print("Invalid choice. Please type title or tasks.")
                    return

                with open(f'{item["date"]}-list.txt', mode="w") as file:
                    file.write(f'{ item["title"]}\n\n'
                    f"{item['date']}\n\n"
                    f"Tasks to be done:\n\n")
                    for task in item["task"]:
                        file.write(f"-{task}\n")
                save_list(self.LISTS)

                print("Made Change successfully.")
                break
            if not found:
                print("No list found for that date.")



