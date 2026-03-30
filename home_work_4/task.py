class ProjectTasks:

    def __init__(self):
        self.__tasks = []

    def add_task(self, description: str, days: int):
        self.__tasks.append((description, days))

    def remove_task(self, description: str):
        self.__tasks = [task for task in self.__tasks if task[0] != description]

    def task_count(self):
        return len(self.__tasks)

    @property
    def tasks(self):
        return list(self.__tasks)
