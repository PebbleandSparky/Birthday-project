import datetime
import smtplib
import random
import sqlite3

connection = sqlite3.connect("friends.db")

cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS friends(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT,
    day TEXT,
    month TEXT,
    year TEXT,
    email TEXT
)
""")

my_email = "deniskuksin1@gmail.com"
password = "leosngbvmfdaeuot"

email_connection = smtplib.SMTP("smtp.gmail.com" , 587)
email_connection.starttls()

email_connection.login(user = my_email, password=password)

with open ("birthday wisher/Birthday Wisher (Day 32) start/quotes.txt", "r") as file:
    quote = file.readlines()

user_choice = input("Welcome to Birthday Wisher! What would you like? \n 1. Add a new person. \n 2. Check all people \n")

if user_choice == "1":
    full_name = input("what is your full name?")
    year = input("Write a year of birth: ")
    month = input("Write a month of birth: ")
    day = input("Write a day of birth: ")
    email = input("What is your email?")

    cursor.execute("""
    INSERT INTO friends(full_name, year, month, day, email) VALUES (?, ?, ?, ?, ?) 
    """, (full_name, year, month, day, email))

    connection.commit() #saves the changes
elif user_choice == "2":
    today = datetime.date.today()

    day = today.day
    month = today.month

    cursor.execute("""
    SELECT * FROM friends WHERE day == ? AND month == ?
    """, (day, month))


    friends = cursor.fetchall()
    for friend in friends:
        random_quote =random.choice(quote)


        id, full_name, day, month, year, email = friend

        email_connection.sendmail(from_addr=my_email, to_addrs=email, msg=f"Subject:Happy Birthday\n\n {random_quote}")

else:
    print("I haven't understood you correctly :(")


random_quote =random.choice(quote)
print(random_quote)





email_connection.close()                   
connection.close()