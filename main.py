class TodoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append({"task": task, "completed": False})

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["completed"] = True
        else:
            print("Noto‘g‘ri indeks!")

    def __str__(self):
        result = ""
        for i, task in enumerate(self.tasks):
            status = "✓" if task["completed"] else "✗"
            result += f"{i}. [{status}] {task['task']}\n"
        return result


todo = TodoList()
todo.add_task("Python o‘rganish")
todo.add_task("Uy vazifasini bajarish")
todo.complete_task(0)

print(todo)
