from read_from_file import TODO_FILE, read_data
from write_to_file import write_data


def number_lines(file_path, output_path):
    """Save a numbered copy of the tasks."""
    numbered_lines = []
    for number, task in enumerate(read_data(file_path), start=1):
        numbered_lines.append(f"{number}. {task}")
    write_data(output_path, numbered_lines)


if __name__ == "__main__":
    number_lines(TODO_FILE, TODO_FILE.with_name("todo_numbered.txt"))
