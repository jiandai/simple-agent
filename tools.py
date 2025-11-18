## tools.py

from pathlib import Path
import os

base_dir = Path("./test")

def read_file(name: str) -> str:
    """
    Reads and returns the content of a file from the test directory.
    
    Args:
        name: The name or relative path of the file to read within the test directory.
    
    Returns:
        The content of the file as a string, or an error message if the file cannot be read.
    """
    try:
        with open(base_dir / name, "r") as f:
            content = f.read()
        return content
    except Exception as e:
        return f"Error: {e}"

def list_files() -> list[str]:
    """
    Lists all files in the test directory recursively.
    
    Returns:
        A list of relative file paths within the test directory.
    """
    file_list = []
    for item in base_dir.rglob("*"):
        file_list.append(str(item.relative_to(base_dir)) )
    return file_list

def rename_file(name: str, new_name: str) -> str:
    """
    Renames a file within the test directory.
    
    Args:
        name: The current name or relative path of the file within the test directory.
        new_name: The new name or relative path for the file within the test directory.
    
    Returns:
        A success message if the file is renamed successfully, or an error message if the operation fails.
    """
    try:
        new_path = base_dir / new_name
        if not str(new_path).startswith(str(base_dir)):
            return "Error: name_name is outside base_dir."
        #os.makedirs(new_path.parent,exist_ok=True)
        os.rename(base_dir/name, new_path)
        return f"File '{name}' successfully renamed to '{new_name}'."
    except Exception as e:
        return f"Error: {e}"

