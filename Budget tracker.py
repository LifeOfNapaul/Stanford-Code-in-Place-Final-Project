def main():
    print("Budget Tracker Program")
    budget = float(input("Enter your total budget for the week ($): "))
    print(f"Your total budget for the week is ${budget}")

    categories = {
        "Rent": 0,
        "Electricity": 0,
        "Water": 0,
        "Food/Groceries": 0,
        "Transport": 0,
        "Laundry": 0,
        "Internet": 0,
        "Others": 0
    }

    total_spent = 0

    while True:
        print("\nCategories:")
        print("1. Rent")
        print("2. Electricity")
        print("3. Water")
        print("4. Food/Groceries")
        print("5. Transport")
        print("6. Laundry")
        print("7. Internet")
        print("8. Others")
        print("10. To exit and Summarize")

        choice = input("Choose a category (1-8) or (10) to EXIT: ")

        if choice == "10":
            print("\nYou've chosen to exit. Summarizing...\n")
            break

        amount = float(input("Enter expense amount ($): "))

        if choice == "1":
            categories["Rent"] += amount
        elif choice == "2":
            categories["Electricity"] += amount
        elif choice == "3":
            categories["Water"] += amount
        elif choice == "4":
            categories["Food/Groceries"] += amount
        elif choice == "5":
            categories["Transport"] += amount
        elif choice == "6":
            categories["Laundry"] += amount
        elif choice == "7":
            categories["Internet"] += amount
        elif choice == "8":
            categories["Others"] += amount
        else:
            print("Invalid choice. Expense not recorded.")
            continue

        total_spent += amount
        remaining = budget - total_spent

        print(f"Expense recorded: ${amount}")
        print(f"Remaining budget: ${remaining}")

    # Final Summary
    remaining = budget - total_spent
    print("\n--- Budget Summary ---")
    print(f"Total spent: ${total_spent}")
    print(f"Remaining: ${remaining}\n")
    print("Breakdown by category:")
    for key, value in categories.items():
        print(f"{key}: ${value}")


if __name__ == "__main__":
    main()
