from read_from_file import TODO_FILE, read_data
from write_to_file import write_data


def sort_data_alph(file_path):
    """Sort the tasks alphabetically and save them in the same file."""
    tasks = read_data(file_path)
    tasks.sort(key=str.casefold)
    write_data(file_path, tasks)


if __name__ == "__main__":
    sort_data_alph(TODO_FILE)
