import sqlite3
from typing import List
import datetime
from basic_python_practice.task_tracker.model import Todo

conn = sqlite3.connect('todos.db')
c = conn.cursor()

def create_table():
    # Todos is the title and then we put in all the fields we want to store and specifying their type
    c.execute("""CREATE TABLE IF NOT EXISTS todos(
	task text,
	category text,
	date_added text,
	date_completed text,
	status integer,
	position integer
	)""")


create_table()


def insert_todo(todo: Todo):
    # gets us our number of todos from the table
    c.execute('select count(*) FROM todos')
    count = c.fetchone()[0]
    # sets position of any new item at the end ot at 0 if there is none
    todo.position = count if count else 0
    with conn:
        # by specifying the Values to insert as a hardcoded regular string and then hardcoding exactly where we are pulling from/where they're going to using a dictionary as a secondary argument, we protect ourselves from SQL injection attacks.This is called parameter substitution syntax
        c.execute('INSERT INTO todos VALUES (:task, :category, :date_added, :date_completed, :status, :position)',
                  {'task': todo.task, 'category': todo.category, 'date_added': todo.date_added,
                   'date_completed': todo.date_completed, 'status': todo.status, 'position': todo.position})


def get_all_todos() -> List[Todo]:
    c.execute('select * from todos')
    # fetches everything
    results = c.fetchall()
    # converts it to our todos attributes as a tuple
    todos = []
    # unpacks and iterates over the tuple to add the values to a todo class instance
    for result in results:
        todos.append(Todo(*result))
    return todos


def delete_todo(position):
    c.execute('select count(*) from todos')
    # get number of items in table
    count = c.fetchone()[0]
    # context manager
    with conn:
        # delete with the parameter substitution syntax we did in the last function
        c.execute("DELETE from todos WHERE position=:position", {"position": position})
        # then shift all remaining items over so that the numbers still are in sequence
        for pos in range(position + 1, count):
            # New function we have to create
            change_position(pos, pos - 1, False)


def change_position(old_position: int, new_position: int, commit=True):
    c.execute('UPDATE todos SET position = :position_new WHERE position = :position_old',
              {'position_old': old_position, 'position_new': new_position})
    if commit:
        conn.commit()


def update_todo(position: int, task: str, category: str):
    with conn:
        if task is not None and category is not None:
            c.execute('UPDATE todos SET task = :task, category = :category WHERE position = :position',
              {'position': position, 'task': task, 'category': category})
        elif task is not None:
            c.execute('UPDATE todos SET task = :task WHERE position = :position', {'position': position, 'task': task})
        elif category is not None:
            c.execute('UPDATE todos SET category = :category WHERE position = : position',
            {'position': position, 'category': category})


def complete_todo(position: int):
    with conn:
        c.execute('UPDATE todos SET status = 2, date_completed = :date_completed WHERE position = :position',
                  {'position': position, 'date_completed': datetime.datetime.now().isoformat()})