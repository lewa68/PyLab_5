import os

def get_human_readable_size(size_bytes):
    units = ['Б', 'КБ', 'МБ', 'ГБ', 'ТБ']
    unit_index = 0
    size = size_bytes
    
    while size > 1023 and unit_index < len(units) - 1:
        size = size / 1024
        unit_index += 1
    
    return f"{round(size)}{units[unit_index]}"

def main():
    result = []
    current_dir = os.getcwd()
    
    for entry in os.listdir(current_dir):
        full_path = os.path.join(current_dir, entry)
        if os.path.isfile(full_path):
            size = os.path.getsize(full_path)
            human_size = get_human_readable_size(size)
            result.append(f"{entry} {human_size}")
    
    print('\n'.join(result))

if __name__ == "__main__":
    main()
