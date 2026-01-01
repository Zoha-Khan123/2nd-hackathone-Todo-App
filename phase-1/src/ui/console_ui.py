from typing import Optional
from src.services.todo_service import TodoService
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich import print
import sys


class ConsoleUI:
    """
    Console-based user interface for the Todo application.

    Handles user input/output and integrates with the TodoService.
    """

    def __init__(self, todo_service: TodoService):
        """
        Initialize the console UI with a TodoService instance.

        Args:
            todo_service: The service to handle business logic
        """
        self.todo_service = todo_service
        self.console = Console()

    def prompt_for_title(self) -> str:
        """
        Prompt the user for a todo title.

        Returns:
            The title entered by the user
        """
        while True:
            title = Prompt.ask("[bold]Enter todo title[/bold]").strip()
            if self.todo_service.validate_title(title):
                return title
            else:
                self.console.print("[red]Error: Title cannot be empty or whitespace-only. Please try again.[/red]")

    def prompt_for_description(self) -> str:
        """
        Prompt the user for a todo description.

        Returns:
            The description entered by the user (can be empty)
        """
        description = Prompt.ask("[bold]Enter todo description (optional)[/bold]", default="")
        return description.strip()

    def add_todo(self) -> bool:
        """
        Handle the process of adding a new todo.

        Returns:
            True if todo was added successfully, False otherwise
        """
        try:
            self.console.print("\n[bold blue]--- Add New Todo ---[/bold blue]")

            # Get title from user
            title = self.prompt_for_title()

            # Get description from user
            description = self.prompt_for_description()

            # Add the todo using the service
            new_todo = self.todo_service.add_todo(title, description)

            # Display success message with assigned ID
            self.console.print(f"\n[green]Success![/green] Todo added with ID: [bold]{new_todo.id}[/bold]")
            self.console.print(f"Title: {new_todo.title}")
            self.console.print(f"Description: {new_todo.description}")

            return True

        except ValueError as e:
            self.console.print(f"\n[red]Error:[/red] {str(e)}")
            return False
        except Exception as e:
            self.console.print(f"\n[red]Unexpected error occurred:[/red] {str(e)}")
            return False

    def display_success_message(self, todo_id: int):
        """
        Display success message with assigned Todo ID.

        Args:
            todo_id: The ID of the newly created Todo
        """
        self.console.print(f"\n[green]Success![/green] New Todo created with ID: [bold]{todo_id}[/bold]")

    def prompt_for_todo_id(self) -> int:
        """
        Prompt the user for a Todo ID to update.

        Returns:
            The ID entered by the user
        """
        while True:
            try:
                todo_id = IntPrompt.ask("[bold]Enter Todo ID to update[/bold]")
                if todo_id > 0:
                    return todo_id
                else:
                    self.console.print("[red]Error: Todo ID must be a positive number. Please try again.[/red]")
            except ValueError:
                self.console.print("[red]Error: Please enter a valid number for Todo ID.[/red]")

    def prompt_for_updated_title(self, current_title: str) -> str:
        """
        Prompt the user for an updated title (optional).

        Args:
            current_title: The current title of the Todo

        Returns:
            The updated title (or empty string if user chooses not to update)
        """
        self.console.print(f"[bold]Current title:[/bold] {current_title}")
        new_title = Prompt.ask("Enter new title (leave blank to keep current)", default="")
        return new_title.strip()

    def prompt_for_updated_description(self, current_description: str) -> str:
        """
        Prompt the user for an updated description (optional).

        Args:
            current_description: The current description of the Todo

        Returns:
            The updated description (or empty string if user chooses not to update)
        """
        self.console.print(f"[bold]Current description:[/bold] {current_description}")
        new_description = Prompt.ask("Enter new description (leave blank to keep current)", default=current_description)
        return new_description

    def update_todo(self) -> bool:
        """
        Handle the process of updating an existing todo.

        Returns:
            True if todo was updated successfully, False otherwise
        """
        try:
            self.console.print("\n[bold blue]--- Update Todo ---[/bold blue]")

            # Get Todo ID from user
            todo_id = self.prompt_for_todo_id()

            # Check if Todo exists
            existing_todo = self.todo_service.get_todo(todo_id)
            if existing_todo is None:
                self.console.print(f"[red]Error: Todo with ID {todo_id} not found[/red]")
                return False

            # Get updated title from user (optional)
            new_title = self.prompt_for_updated_title(existing_todo.title)
            if new_title and not self.todo_service.validate_title(new_title):
                self.console.print("[red]Error: Title cannot be empty[/red]")
                return False

            # Get updated description from user (optional)
            new_description = self.prompt_for_updated_description(existing_todo.description)

            # Check if no changes were made
            if (new_title == "" or new_title == existing_todo.title) and \
               (new_description == existing_todo.description):
                self.console.print("\n[yellow]No changes made[/yellow]")
                return True

            # Prepare update parameters
            title_to_update = new_title if new_title != "" else None
            description_to_update = new_description if new_description != existing_todo.description else None

            # Update the todo using the service
            updated_todo = self.todo_service.update_todo(
                todo_id,
                title=title_to_update,
                description=description_to_update
            )

            if updated_todo:
                self.console.print(f"\n[green]Success![/green] Todo {todo_id} updated successfully!")
                self.console.print(f"New Title: {updated_todo.title}")
                self.console.print(f"New Description: {updated_todo.description}")
                return True
            else:
                self.console.print(f"\n[red]Error: Failed to update Todo with ID {todo_id}[/red]")
                return False

        except ValueError as e:
            self.console.print(f"\n[red]Error:[/red] {str(e)}")
            return False
        except Exception as e:
            self.console.print(f"\n[red]Unexpected error occurred:[/red] {str(e)}")
            return False

    def show_main_menu(self) -> str:
        """
        Display the main menu and get user choice.

        Returns:
            The user's menu choice
        """
        self.console.print("\n[bold blue]Main Menu:[/bold blue]")
        self.console.print("1. [green]Add Todo[/green]")
        self.console.print("2. [blue]View Todos[/blue]")
        self.console.print("3. [yellow]Update Todo[/yellow]")
        self.console.print("4. [red]Delete Todo[/red]")
        self.console.print("5. [magenta]Mark Todo Complete/Incomplete[/magenta]")
        self.console.print("6. [cyan]Exit[/cyan]")

        choice = Prompt.ask("[bold]Select an option (1-6)[/bold]")
        return choice.strip()

    def prompt_for_delete_todo_id(self) -> int:
        """
        Prompt the user for a Todo ID to delete.

        Returns:
            The ID entered by the user
        """
        while True:
            try:
                todo_id = IntPrompt.ask("[bold]Enter Todo ID to delete[/bold]")
                if todo_id > 0:
                    return todo_id
                else:
                    self.console.print("[red]Error: Todo ID must be a positive number. Please try again.[/red]")
            except ValueError:
                self.console.print("[red]Error: Please enter a valid number for Todo ID.[/red]")

    def confirm_deletion(self, todo) -> bool:
        """
        Ask the user to confirm deletion of a Todo.

        Args:
            todo: The Todo object to be deleted

        Returns:
            True if user confirms deletion, False if user cancels
        """
        self.console.print(f"\n[bold red]Todo to delete:[/bold red]")
        self.console.print(f"  [bold]ID:[/bold] {todo.id}")
        self.console.print(f"  [bold]Title:[/bold] {todo.title}")
        self.console.print(f"  [bold]Description:[/bold] {todo.description}")
        status = "[green]Complete[/green]" if todo.completed else "[red]Incomplete[/red]"
        self.console.print(f"  [bold]Status:[/bold] {status}")

        while True:
            confirmation = Prompt.ask(f"\n[bold]Are you sure you want to delete this Todo?[/bold] ([green]Y[/green]/[red]N[/red])", choices=["Y", "N", "y", "n"], default="N")
            if confirmation.upper() in ['Y', 'YES']:
                return True
            elif confirmation.upper() in ['N', 'NO']:
                return False

    def delete_todo(self) -> bool:
        """
        Handle the process of deleting an existing todo.

        Returns:
            True if todo was deleted successfully, False otherwise
        """
        try:
            self.console.print("\n[bold red]--- Delete Todo ---[/bold red]")

            # Get Todo ID from user
            todo_id = self.prompt_for_delete_todo_id()

            # Check if Todo exists
            existing_todo = self.todo_service.get_todo(todo_id)
            if existing_todo is None:
                self.console.print(f"[red]Error: Todo with ID {todo_id} not found[/red]")
                return False

            # Ask for confirmation before deletion
            if not self.confirm_deletion(existing_todo):
                self.console.print("\n[yellow]Deletion cancelled[/yellow]")
                return False

            # Delete the todo using the service
            deleted = self.todo_service.delete_todo(todo_id)

            if deleted:
                self.console.print(f"\n[green]Success![/green] Todo {todo_id} deleted successfully!")
                return True
            else:
                self.console.print(f"\n[red]Error: Failed to delete Todo with ID {todo_id}[/red]")
                return False

        except ValueError as e:
            self.console.print(f"\n[red]Error:[/red] {str(e)}")
            return False
        except Exception as e:
            self.console.print(f"\n[red]Unexpected error occurred:[/red] {str(e)}")
            return False

    def return_to_main_menu(self):
        """
        Placeholder for returning to main menu.
        In a console app, this typically means just returning control to the main loop.
        """
        self.console.print("\n[yellow]Returning to main menu...[/yellow]")
        # This is handled by the main application loop

    def view_todos(self):
        """
        Display all todos in a rich table format with ID, Title, Description, and Status.

        Returns:
            bool: True if operation completed successfully
        """
        self.console.print("\n[bold blue]--- View Todos ---[/bold blue]")

        # Get all todos from the service
        todos = self.todo_service.get_all_todos()

        # Check if there are any todos to display
        if not todos:
            self.console.print("[yellow]No todos found[/yellow]")
            return True

        # Create a rich table
        table = Table(title="Todo List", show_header=True, header_style="bold magenta")
        table.add_column("ID", style="dim", width=5)
        table.add_column("Title", min_width=15)
        table.add_column("Description", min_width=20)
        table.add_column("Status", justify="center")

        # Add each todo as a row in the table
        for todo in todos:
            status = "[green]✓ Complete[/green]" if todo.completed else "[red]✗ Incomplete[/red]"
            table.add_row(
                str(todo.id),
                todo.title,
                todo.description or "",
                status
            )

        # Print the table
        self.console.print(table)

        return True

    def prompt_for_todo_id_to_toggle(self) -> int:
        """
        Prompt the user for a Todo ID to toggle status.

        Returns:
            The ID entered by the user
        """
        while True:
            try:
                todo_id = IntPrompt.ask("[bold]Enter Todo ID to toggle status[/bold]")
                if todo_id > 0:
                    return todo_id
                else:
                    self.console.print("[red]Error: Todo ID must be a positive number. Please try again.[/red]")
            except ValueError:
                self.console.print("[red]Error: Please enter a valid number for Todo ID.[/red]")

    def prompt_for_status_selection(self, current_status: bool) -> bool:
        """
        Prompt the user to select the new status for a todo.

        Args:
            current_status: The current completion status of the todo

        Returns:
            The new completion status (True for Complete, False for Incomplete)
        """
        current_status_str = "[green]Complete[/green]" if current_status else "[red]Incomplete[/red]"
        self.console.print(f"[bold]Current status:[/bold] {current_status_str}")

        self.console.print("\n[bold]Select new status:[/bold]")
        self.console.print("1. [green]Complete[/green]")
        self.console.print("2. [red]Incomplete[/red]")
        self.console.print("3. [blue]Toggle (switch current status)[/blue]")

        while True:
            choice = Prompt.ask("[bold]Select an option (1-3)[/bold]", choices=["1", "2", "3"], default="3")

            if choice == "1":
                return True
            elif choice == "2":
                return False
            elif choice == "3":
                return not current_status  # Toggle the status

    def toggle_todo_status(self) -> bool:
        """
        Handle the process of toggling a todo's completion status.

        Returns:
            True if todo status was toggled successfully, False otherwise
        """
        try:
            self.console.print("\n[bold magenta]--- Toggle Todo Status ---[/bold magenta]")

            # Get Todo ID from user
            todo_id = self.prompt_for_todo_id_to_toggle()

            # Check if Todo exists
            existing_todo = self.todo_service.get_todo(todo_id)
            if existing_todo is None:
                self.console.print(f"[red]Error: Todo with ID {todo_id} not found[/red]")
                return False

            # Get new status from user
            new_status = self.prompt_for_status_selection(existing_todo.completed)

            # Update the todo using the service
            updated_todo = self.todo_service.update_todo(
                todo_id,
                completed=new_status
            )

            if updated_todo:
                new_status_str = "[green]Complete[/green]" if updated_todo.completed else "[red]Incomplete[/red]"
                self.console.print(f"\n[green]Success![/green] Todo {todo_id} status updated successfully!")
                self.console.print(f"New Status: {new_status_str}")
                return True
            else:
                self.console.print(f"\n[red]Error: Failed to update Todo with ID {todo_id}[/red]")
                return False

        except ValueError as e:
            self.console.print(f"\n[red]Error:[/red] {str(e)}")
            return False
        except Exception as e:
            self.console.print(f"\n[red]Unexpected error occurred:[/red] {str(e)}")
            return False