# Just a file to run tests on.

from task_utils import create_task

new_task = create_task(title = "x")

print(new_task)
print(new_task.title)
print(new_task.priority)
print(new_task.frequency)