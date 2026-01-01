from src.services.todo_service import TodoService
from src.ui.console_ui import ConsoleUI


def main():
    """
    Main entry point for the Todo application.
    Initializes the application and starts the main loop.
    """
    print("Welcome to the Todo Application!")
    print("Initializing application...")

    # Initialize the service and UI
    todo_service = TodoService()
    console_ui = ConsoleUI(todo_service)

    print("Application initialized successfully!")

    # Show main menu
    while True:
        choice = console_ui.show_main_menu()

        if choice == "1":
            console_ui.add_todo()
        elif choice == "2":
            console_ui.view_todos()
        elif choice == "3":
            console_ui.update_todo()
        elif choice == "4":
            console_ui.delete_todo()
        elif choice == "5":
            console_ui.toggle_todo_status()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please select 1-6.")


if __name__ == "__main__":
    main()