import datetime as dt
import re

class ViewList:
    def __init__(self):
        user_date = input("Please enter the date like(YYYY-MM-DD) :  ")

        try:
            if user_date:
                user_date = dt.datetime.strptime(user_date,"%Y-%m-%d").strftime("%Y-%m-%d")
                with open(f"{user_date}-list.txt", mode="r") as file:
                    data = file.read()
                    print(data)

            else:
                print("No list found for that date.")

        except FileNotFoundError:
            print("List for that date is not created.")



