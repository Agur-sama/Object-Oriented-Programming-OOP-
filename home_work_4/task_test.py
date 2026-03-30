from task import ProjectTasks

project = ProjectTasks()

project.add_task("Разработка интерфейса", 5)
project.add_task("Тестирование", 3)
project.add_task("Документация", 2)

print("Задачи проекта:")
for desc, days in project.tasks:
    print(f"{desc} - {days} дней")

count = project.task_count()
print("Всего задач:", count)

project.remove_task("Тестирование")

print("\nЗадачи после удаления тестирования:")
for desc, days in project.tasks:
    print(f"{desc} - {days} дней")

count = project.task_count()
print("Всего задач:", count)
