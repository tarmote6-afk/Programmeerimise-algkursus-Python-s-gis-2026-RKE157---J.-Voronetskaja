from read_from_file import TODO_FILE


def add_to_file(file_path, task):
    """Add a task on its own line."""
    task = task.strip()
    if not task:
        return

    with open(file_path, "a+", encoding="utf-8") as file:
        file.seek(0)
        content = file.read()
        if content and not content.endswith("\n"):
            file.write("\n")
        file.write(task + "\n")


if __name__ == "__main__":
    uus_ulesanne = input("Sisesta uus ülesanne: ")
    add_to_file(TODO_FILE, uus_ulesanne)
