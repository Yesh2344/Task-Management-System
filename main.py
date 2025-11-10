# Minor edit
import click
from task_manager import TaskManager
from utils import is_valid_date

@click.group()
@click.pass_context
def cli(ctx):
    """Task Management System"""
    ctx.ensure_object(dict)
    ctx.obj['task_manager'] = TaskManager()

@cli.command()
@click.pass_context
def add(ctx):
    """Add a new task"""
    title = click.prompt("Task title")
    description = click.prompt("Task description", default="")
    due_date = click.prompt("Due date (YYYY-MM-DD)", default="")
    while due_date and not is_valid_date(due_date):
        click.echo("Invalid date format. Please use YYYY-MM-DD.")
        due_date = click.prompt("Due date (YYYY-MM-DD)", default="")
    priority = click.prompt("Priority (high, medium, low)", default="medium", type=click.Choice(['high', 'medium', 'low'], case_sensitive=False))

    ctx.obj['task_manager'].add_task(title, description, due_date, priority)
    click.echo("Task added successfully!")

@cli.command()
@click.pass_context
@click.option('--priority', '-p', type=click.Choice(['high', 'medium', 'low'], case_sensitive=False), help="Filter by priority")
@click.option('--due', '-d', help="Filter by due date (YYYY-MM-DD)")
def list(ctx, priority, due):
    """List all tasks"""
    tasks = ctx.obj['task_manager'].list_tasks(priority=priority, due_date=due)
    if not tasks:
        click.echo("No tasks found.")
        return

    for task in tasks:
        click.echo(f"ID: {task['id']}")
        click.echo(f"Title: {task['title']}")
        click.echo(f"Description: {task['description']}")
        click.echo(f"Due Date: {task['due_date']}")
        click.echo(f"Priority: {task['priority']}")
        click.echo(f"Completed: {task['completed']}")
        click.echo("-" * 20)

@cli.command()
@click.argument('task_id', type=int)
@click.pass_context
def complete(ctx, task_id):
    """Mark a task as complete"""
    try:
        ctx.obj['task_manager'].complete_task(task_id)
        click.echo("Task marked as complete!")
    except ValueError as e:
        click.echo(str(e))

@cli.command()
@click.argument('task_id', type=int)
@click.pass_context
def edit(ctx, task_id):
    """Edit an existing task"""
    try:
        task = ctx.obj['task_manager'].get_task(task_id)

        title = click.prompt("New task title", default=task['title'])
        description = click.prompt("New task description", default=task['description'])
        due_date = click.prompt("New due date (YYYY-MM-DD)", default=task['due_date'])
        while due_date and not is_valid_date(due_date):
            click.echo("Invalid date format. Please use YYYY-MM-DD.")
            due_date = click.prompt("New due date (YYYY-MM-DD)", default=task['due_date'])
        priority = click.prompt("New priority (high, medium, low)", default=task['priority'], type=click.Choice(['high', 'medium', 'low'], case_sensitive=False))

        ctx.obj['task_manager'].edit_task(task_id, title, description, due_date, priority)
        click.echo("Task updated successfully!")
    except ValueError as e:
        click.echo(str(e))



if __name__ == '__main__':
    cli(obj={})