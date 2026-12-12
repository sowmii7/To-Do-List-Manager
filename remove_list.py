from storage import save_list
import os

class RemoveList:
    def __init__(self, lists):

        self.LISTS = lists

        user_date = input("Please enter the date you would like to remove  like(YYYY-MM-DD): ")

        found = False

        for item in self.LISTS:
            if item["date"] == user_date:
                found = True
                self.LISTS.remove(item)
                save_list(self.LISTS)

                txt_file = f"{user_date}-list.txt"
                if os.path.exists(txt_file):
                    os.remove(txt_file)

                print("List removed successfully")
                break

            if not found:
                print("No list found for that date.")

