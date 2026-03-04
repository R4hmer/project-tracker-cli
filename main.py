import argparse
from rich import print
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data

def add_user(args):
    data = load_data()
    user = User(args.name, args.email)
    data["users"].append(user.to_dict())
    save_data(data)
    print("[green]User added successfully![/green]")

def list_users(args):
    data = load_data()
    for user in data["users"]:
        print(user)

def add_project(args):
    data = load_data()
    project = Project(args.title, args.description, args.due, args.user_id)
    data["projects"].append(project.to_dict())
    save_data(data)
    print("[green]Project added successfully![/green]")

def add_task(args):
    data = load_data()
    task = Task(args.title, args.project_id, args.assigned_to)
    data["tasks"].append(task.to_dict())
    save_data(data)
    print("[green]Task added successfully![/green]")

def complete_task(args):
    data = load_data()
    for task in data["tasks"]:
        if task["id"] == args.task_id:
            task["status"] = "Completed"
    save_data(data)
    print("[green]Task marked as complete![/green]")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Project Tracker CLI")
    subparsers = parser.add_subparsers()

    add_user_parser = subparsers.add_parser("add-user")
    add_user_parser.add_argument("--name", required=True)
    add_user_parser.add_argument("--email", required=True)
    add_user_parser.set_defaults(func=add_user)

    list_users_parser = subparsers.add_parser("list-users")
    list_users_parser.set_defaults(func=list_users)

    add_project_parser = subparsers.add_parser("add-project")
    add_project_parser.add_argument("--title", required=True)
    add_project_parser.add_argument("--description", required=True)
    add_project_parser.add_argument("--due", required=True)
    add_project_parser.add_argument("--user_id", type=int, required=True)
    add_project_parser.set_defaults(func=add_project)

    add_task_parser = subparsers.add_parser("add-task")
    add_task_parser.add_argument("--title", required=True)
    add_task_parser.add_argument("--project_id", type=int, required=True)
    add_task_parser.add_argument("--assigned_to", required=True)
    add_task_parser.set_defaults(func=add_task)

    complete_task_parser = subparsers.add_parser("complete-task")
    complete_task_parser.add_argument("--task_id", type=int, required=True)
    complete_task_parser.set_defaults(func=complete_task)

    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()