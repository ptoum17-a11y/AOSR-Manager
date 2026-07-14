def main():
    print("=" * 50)
    print("        AOSR MANAGER")
    print("=" * 50)

    while True:
        print("\nChoose an action:")
        print("1. Create project")
        print("2. Open project")
        print("3. Import registry")
        print("4. Documents")
        print("5. Generate AOSR")
        print("0. Exit")

        choice = input("\nSelect: ")

        if choice == "1":
            print("Creating project...")
        elif choice == "2":
            print("Opening project...")
        elif choice == "3":
            print("Importing registry...")
        elif choice == "4":
            print("Documents...")
        elif choice == "5":
            print("Generating AOSR...")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Wrong choice!")

if __name__ == "__main__":
    main()