def write_data(file_path, lines):
    """Replace the file contents with the given lines."""
    with open(file_path, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")
