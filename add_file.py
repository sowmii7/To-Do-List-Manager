import datetime as dt
from storage import load_list, save_list

class AddFile:
    def __init__(self):
        self.LISTS = load_list()

    def add_chosen(self):
        today = dt.datetime.today().strftime('%Y-%m-%d')

        user_title = str(input("Enter title of your List: "))

        tasks = str(input("Enter the new tasks separated by commas:  "))

        task_list = [ task.strip() for task in tasks.split(",")]

        self.add_list(today, user_title, task_list)

    def add_list(self,date, title, task):

        entry = {
            "title": title,
            "date": date,
            "task": task,
        }

        self.LISTS.append(entry)
        save_list(self.LISTS)

        with open(f"{entry["date"]}-list.txt", mode="w") as file:
            file.write(
                f"{title}\n\n"
                f"{entry["date"]}\n\n"
                f"Tasks to be done:\n\n")
            for item in entry["task"]:
                file.write(f"-{item}\n")

        print("Created List successfully")




