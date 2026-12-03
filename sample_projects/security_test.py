import os
import sqlite3

PASSWORD = "DEMO_ONLY_NOT_A_REAL_PASSWORD"

 get_user(user_id):
    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    query = "SELECT * FROM users WHERE id = " + user_id
    cursor.execute(query)

    return cursor.fetchall()


def run_command():
    command = input("Enter command: ")
    os.system(command)


def divide(a, b):
    return a / b


def main):
    print(get_user("1 OR 1=1"))
    print(divide(10, 0))


if __name__ == "__main__":
    main(
