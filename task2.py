import zipfile
import sys

def get_human_readable_size(size_bytes):
    units = ['Б', 'КБ', 'МБ', 'ГБ', 'ТБ']
    unit_index = 0
    size = size_bytes
    
    while size > 1023 and unit_index < len(units) - 1:
        size = size / 1024
        unit_index += 1
    
    return f"{round(size)}{units[unit_index]}"

def display_zip_structure(zip_path):
    with zipfile.ZipFile(zip_path, 'r') as zf:
        for file_info in zf.infolist():
            parts = file_info.filename.split('/')
            level = len(parts) - 1
            indent = '  ' * level
            
            name = parts[-1]
            
            if not name:
                continue
            
            if not file_info.is_dir():
                size = get_human_readable_size(file_info.file_size)
                print(f"{indent}{name} {size}")
            else:
                print(f"{indent}{name}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 task2.py <zip_file>")
    else:  
        zip_path = sys.argv[1]
        try:
            display_zip_structure(zip_path)
        except FileNotFoundError:
            print(f"Error: File '{zip_path}' not found")
        except zipfile.BadZipFile:
            print(f"Error: '{zip_path}' is not a valid zip file")

if __name__ == "__main__":
    main()
