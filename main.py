from typing import List, Dict

class User:
    def __init__(self, user_id: int, username: str, email: str, role: str = "user"):
        self.user_id = user_id
        self.username = username
        self.email = email
        self.role = role
        self.projects: List[Project] = []

    def create_project(self, project_name: str, year: int, subject: str, description: str = ""):
        project = Project(len(self.projects) + 1, project_name, year, subject, self.user_id, description)
        self.projects.append(project)
        return project

    def __repr__(self):
        return f"User({self.username}, role={self.role})"


class Project:
    def __init__(self, project_id: int, name: str, year: int, subject: str, owner_id: int, description: str = ""):
        self.project_id = project_id
        self.name = name
        self.year = year
        self.subject = subject
        self.owner_id = owner_id
        self.description = description
        self.functions: List[Function] = []

    def add_function(self, name: str, code_snippet: str, description: str = ""):
        function = Function(len(self.functions) + 1, name, code_snippet, description, self.project_id)
        self.functions.append(function)
        return function

    def __repr__(self):
        return f"Project({self.name}, year={self.year}, subject={self.subject})"


class Function:
    def __init__(self, function_id: int, name: str, code_snippet: str, description: str, project_id: int):
        self.function_id = function_id
        self.name = name
        self.code_snippet = code_snippet
        self.description = description
        self.project_id = project_id

    def __repr__(self):
        return f"Function({self.name})"


# Пример использования:

if __name__ == "__main__":
    user = User(1, "alice", "alice@example.com")
    project = user.create_project("Calculator", 2024, "Mathematics", "Simple calculator project")

    project.add_function("add", "def add(a, b): return a + b", "Функция сложения")
    project.add_function("subtract", "def subtract(a, b): return a - b", "Функция вычитания")

    print(user)
    for p in user.projects:
        print(p)
        for f in p.functions:
            print(f" - {f.name}: {f.description}")