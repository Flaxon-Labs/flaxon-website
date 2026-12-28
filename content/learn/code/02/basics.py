name = "Ana"
tasks = ["Learn Python", "Learn Flaxon"]
settings = {"theme": "dark", "size": 2}


def greet(person):
    return f"Hi, {person}!"


class Task:
    def __init__(self, title):
        self.title = title
        self.done = False


print(greet(name))
print(len(tasks), "tasks; theme:", settings["theme"])
first = Task(tasks[0])
first.done = True
print(first.title, first.done)
