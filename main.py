import time
import pandas as pd


def start_timer():
    minutes = int(input("Enter study time in minutes: "))
    if minutes <= 0:
        print("Enter a positive number.")
        return

    print("Study session started.")
    for seconds in range(minutes * 60, 0, -1):
        print("Time left:", seconds // 60, "minutes", seconds % 60, "seconds")
        time.sleep(1)
    print("Study session complete.")


def add_session():
    subject = input("Enter subject: ")
    minutes = int(input("Enter study minutes: "))

    if minutes <= 0:
        print("Enter a positive number.")
        return

    try:
        records = pd.read_csv("study_sessions.csv")
    except FileNotFoundError:
        records = pd.DataFrame(columns=["Subject", "Minutes"])

    new_record = pd.DataFrame([[subject, minutes]],
                              columns=["Subject", "Minutes"])
    records = pd.concat([records, new_record], ignore_index=True)
    records.to_csv("study_sessions.csv", index=False)
    print("Study session saved.")


def show_sessions():
    try:
        records = pd.read_csv("study_sessions.csv")
        print(records)
        print("Total study minutes:", records["Minutes"].sum())
    except FileNotFoundError:
        print("No study sessions have been saved.")


def main():
    while True:
        print("\nEXAM READY TIMER")
        print("1. Start a study timer")
        print("2. Save a study session")
        print("3. View study records")
        print("0. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            start_timer()
        elif choice == "2":
            add_session()
        elif choice == "3":
            show_sessions()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
