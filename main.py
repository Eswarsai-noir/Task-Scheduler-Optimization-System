import heapq
import pandas as pd
from dataclasses import dataclass

@dataclass
class Task:
    name: str
    priority: int
    deadline: int
    execution_time: int
    profit: int


tasks = [
    Task("Assignment", 5, 4, 2, 100),
    Task("Project", 9, 3, 1, 300),
    Task("Coding Practice", 8, 5, 2, 250),
    Task("Meeting", 4, 2, 1, 50),
    Task("Research", 7, 6, 3, 200),
]


def validate_tasks(tasks):
    valid = []

    for task in tasks:
        if (
            task.priority > 0 and
            task.deadline > 0 and
            task.execution_time > 0 and
            task.profit > 0
        ):
            valid.append(task)

    return valid


def sort_tasks(tasks):
    return sorted(tasks, key=lambda x: x.deadline)


def build_priority_queue(tasks):
    heap = []

    for task in tasks:
        heapq.heappush(
            heap,
            (-task.priority, task)
        )

    return heap


def schedule_tasks(heap):
    current_time = 0

    completed = []
    missed = []

    total_profit = 0

    while heap:

        _, task = heapq.heappop(heap)

        start = current_time
        end = current_time + task.execution_time

        if end <= task.deadline:

            completed.append(
                (task, start, end)
            )

            total_profit += task.profit

        else:
            missed.append(task)

        current_time = end

    return completed, missed, total_profit


def generate_reports(completed, missed, total_profit):

    report = []

    report.append("TASK SCHEDULER REPORT\n")

    report.append("\nCOMPLETED TASKS\n")

    for task, start, end in completed:

        report.append(
            f"{task.name} | Start:{start} End:{end}"
        )

    report.append("\nMISSED TASKS\n")

    for task in missed:

        report.append(task.name)

    report.append(
        f"\nTOTAL PROFIT: {total_profit}"
    )

    with open(
        "outputs/report.txt",
        "w"
    ) as f:

        for line in report:
            f.write(line + "\n")

    rows = []

    for task, start, end in completed:

        rows.append([
            task.name,
            start,
            end,
            task.profit
        ])

    df = pd.DataFrame(
        rows,
        columns=[
            "Task",
            "Start",
            "End",
            "Profit"
        ]
    )

    df.to_csv(
        "outputs/report.csv",
        index=False
    )


def main():

    print("\nTASK SCHEDULER OPTIMIZATION SYSTEM\n")

    valid_tasks = validate_tasks(tasks)

    sorted_tasks = sort_tasks(valid_tasks)

    heap = build_priority_queue(sorted_tasks)

    completed, missed, total_profit = schedule_tasks(heap)

    print("\nOPTIMIZED SCHEDULE\n")

    for task, start, end in completed:

        print(
            f"{task.name} "
            f"[{start}-{end}] "
            f"Profit={task.profit}"
        )

    print("\nMISSED TASKS")

    for task in missed:
        print(task.name)

    print(
        f"\nTOTAL PROFIT = {total_profit}"
    )

    generate_reports(
        completed,
        missed,
        total_profit
    )

    print(
        "\nReports saved in outputs/"
    )


if __name__ == "__main__":
    main()
    