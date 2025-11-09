import argparse

def format_text_block(frame_height, frame_width, file_name):
    try:
        with open(file_name, 'r', encoding='utf-8') as f:
            content = f.read()
        
        lines = []
        current_line = ""
        
        for char in content:
            if char == '\n':
                lines.append(current_line)
                current_line = ""
                if len(lines) >= frame_height:
                    break
            else:
                current_line += char
                if len(current_line) >= frame_width:
                    lines.append(current_line)
                    current_line = ""
                    if len(lines) >= frame_height:
                        break
        
        if current_line and len(lines) < frame_height:
            lines.append(current_line)
        
        while len(lines) < frame_height:
            lines.append("")
        
        return '\n'.join(lines[:frame_height])
        
    except Exception as e:
        return str(e)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--frame-height', type=int, required=True, help='Height of the frame')
    parser.add_argument('--frame-width', type=int, required=True, help='Width of the frame')
    parser.add_argument('filename', help='File to format')
    
    args = parser.parse_args()
    
    result = format_text_block(args.frame_height, args.frame_width, args.filename)
    print(result)

if __name__ == "__main__":
    main()
