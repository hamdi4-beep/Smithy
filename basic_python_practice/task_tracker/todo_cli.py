import typer
from rich.console import Console
from rich.table import Table
from basic_python_practice.task_tracker.model import Todo
from basic_python_practice.task_tracker.database import get_all_todos, delete_todo, insert_todo, complete_todo, update_todo

console = Console()

app = typer.Typer()

@app.command(short_help="Adds an Item")
def add(task: str, category: str):
    typer.echo(f"adding {task}, {category}")
    todo = Todo(task, category)
    insert_todo(todo)
    show()


@app.command(short_help="Deletes an Item")
def delete(position: int):
    typer.echo(f"deleting {position}")
    # indices in UI start at 1, but in database at 0 so we need to use position -1 here to get the right position regardless of the position #
    delete_todo(position - 1)
    show()


@app.command(short_help="Updates an Item")
def update(position: int, task: str = None, category: str = None):
    typer.echo(f"updating{position}")
    update_todo(position - 1, task, category)
    show()


@app.command(short_help="Marks an item complete")
def complete(position: int):
    typer.echo(f"complete {position}")
    complete_todo(position - 1)
    show()


# Now we are changing this from hardcode to allowing input by changing tasks
@app.command(short_help="Display all Todo list Items")
def show():
    tasks = get_all_todos()
    console.print("[bold magenta]Todos![/bold magenta]", ":laptop:")

    table = Table(show_header=True, header_style="bold blue")
    table.add_column("#", style="dim", width = 6)
    table.add_column("Todo", min_width=20)
    table.add_column("Category", min_width=12, justify="right")
    table.add_column("Done", min_width=12, justify="right")

    for index, task in enumerate(tasks, start=1):
        # here where we used this tuple we can now use the attributes from our todo class
        c = get_category_color(task.category)
        is_done_str = ":checkbox:" if task.status == 2 else ":x:"
        table.add_row(str(index), task.task, f"[{c}]{task.category}[/{c}]", is_done_str)
    console.print(table)

def get_category_color(category):
    COLORS = {'Errands': 'magenta', 'YouTube': 'red', 'Personal Growth': 'green', 'Code': 'blue'}
    if category in COLORS:
        return COLORS[category]
    return 'white'

if __name__ == "__main__":
    app()