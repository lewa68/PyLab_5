import os
import sys

def get_human_readable_size(size_bytes):
    units = ['Б', 'КБ', 'МБ', 'ГБ', 'ТБ']
    unit_index = 0
    size = size_bytes
    
    while size > 1023 and unit_index < len(units) - 1:
        size = size / 1024
        unit_index += 1
    
    return f"{round(size)}{units[unit_index]}"

def get_directory_size(path):
    total_size = 0
    try:
        for entry in os.scandir(path):
            if entry.is_file(follow_symlinks=False):
                try:
                    total_size += entry.stat(follow_symlinks=False).st_size
                except (OSError, PermissionError):
                    pass
            elif entry.is_dir(follow_symlinks=False):
                total_size += get_directory_size(entry.path)
    except (OSError, PermissionError):
        pass
    return total_size

def find_top_directories(root_path, top_n=10):
    items = []
    
    try:
        for entry in os.scandir(root_path):
            try:
                if entry.is_file(follow_symlinks=False):
                    size = entry.stat(follow_symlinks=False).st_size
                    items.append((entry.name, size))
                elif entry.is_dir(follow_symlinks=False):
                    size = get_directory_size(entry.path)
                    items.append((entry.name, size))
            except (OSError, PermissionError):
                pass
    except (OSError, PermissionError):
        pass
    
    items.sort(key=lambda x: x[1], reverse=True)
    
    return items[:top_n]

def main():
    if len(sys.argv) < 2:
        path = os.getcwd()
    else:
        path = sys.argv[1]
    
    if not os.path.exists(path):
        print(f"Error: Path '{path}' does not exist")
        return
    
    top_dirs = find_top_directories(path)
    
    for name, size in top_dirs:
        human_size = get_human_readable_size(size)
        print(f" {name:<50} - {human_size:>5}")

if __name__ == "__main__":
    main()
