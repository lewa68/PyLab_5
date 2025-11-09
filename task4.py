import os
import shutil
from datetime import datetime

def make_reserve_arc(source, dest):
    os.makedirs(dest, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    archive_name = f"archive_{timestamp}"
    
    archive_path = os.path.join(dest, archive_name)
    
    shutil.make_archive(archive_path, 'zip', source)
    
    return f"{archive_path}.zip"

if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 3:
        source = sys.argv[1]
        dest = sys.argv[2]
        result = make_reserve_arc(source, dest)
        print(f"Archive created: {result}")
    else:
        print("Usage: python3 task4.py <source_dir> <dest_dir>")
