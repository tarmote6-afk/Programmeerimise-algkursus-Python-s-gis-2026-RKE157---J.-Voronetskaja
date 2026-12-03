from pathlib import Path


TODO_FILE = Path(__file__).resolve().parent / "data" / "todo.txt"


def read_data(file_path):
    """Read the tasks and remove extra whitespace."""
    read = []
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            rida = line.strip()
            if rida:
                read.append(rida)
    return read


if __name__ == "__main__":
    for task in read_data(TODO_FILE):
        print(task)
