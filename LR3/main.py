"""Start module of application"""

import tasks
import utils

tasks_list = [tasks.task_1, tasks.task_2, tasks.task_3,
              tasks.task_4, tasks.task_5, tasks.exit_task]


def print_tasks_list():
    """Outputs all tasks list"""
    print("Tasks: ")
    for i, task in enumerate(tasks_list):
        print(f"{" " * 2}{i + 1}. {task.__doc__}")


def main():
    """App access point"""

    print_tasks_list()

    while True:
        n = utils.int_input("Write task num: ")

        if n - 1 in range(len(tasks_list)):
            tasks_list[n - 1]()
            print()
            print_tasks_list()
        else:
            print(f"Task {n} not found!")


if __name__ == "__main__":
    main()
