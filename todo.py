import json
import os

DATA_FILE = "todos.json"


def load_todos():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE) as f:
        return json.load(f)


def save_todos(todos):
    with open(DATA_FILE, "w") as f:
        json.dump(todos, f, indent=2)


def list_todos(todos):
    if not todos:
        print("No todos yet.")
        return
    for i, todo in enumerate(todos, 1):
        status = "x" if todo["done"] else " "
        print(f"  [{status}] {i}. {todo['text']}")


def add_todo(todos, text):
    todos.append({"text": text, "done": False})
    save_todos(todos)
    print(f"Added: {text}")


def complete_todo(todos, index):
    if index < 1 or index > len(todos):
        print("Invalid number.")
        return
    todos[index - 1]["done"] = True
    save_todos(todos)
    print(f"Completed: {todos[index - 1]['text']}")


def delete_todo(todos, index):
    if index < 1 or index > len(todos):
        print("Invalid number.")
        return
    removed = todos.pop(index - 1)
    save_todos(todos)
    print(f"Deleted: {removed['text']}")


def print_help():
    print("Commands:")
    print("  list              - show all todos")
    print("  add <text>        - add a new todo")
    print("  done <number>     - mark a todo complete")
    print("  delete <number>   - delete a todo")
    print("  quit              - exit")


def main():
    print("Todo App - type 'help' for commands")
    todos = load_todos()

    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not line:
            continue

        parts = line.split(maxsplit=1)
        cmd = parts[0].lower()
        arg = parts[1] if len(parts) > 1 else ""

        if cmd in ("list", "ls"):
            list_todos(todos)
        elif cmd == "add":
            if not arg:
                print("Usage: add <text>")
            else:
                add_todo(todos, arg)
        elif cmd == "done":
            if not arg.isdigit():
                print("Usage: done <number>")
            else:
                complete_todo(todos, int(arg))
        elif cmd == "delete":
            if not arg.isdigit():
                print("Usage: delete <number>")
            else:
                delete_todo(todos, int(arg))
        elif cmd in ("help", "h", "?"):
            print_help()
        elif cmd in ("quit", "exit", "q"):
            break
        else:
            print(f"Unknown command: {cmd}. Type 'help' for commands.")


if __name__ == "__main__":
    main()
