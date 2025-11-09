import sys

def main():
    should_sort = False
    args = sys.argv[1:]
    
    if '--sort' in args:
        should_sort = True
        args.remove('--sort')
    
    pairs = {}
    for arg in args:
        if '=' in arg:
            key, value = arg.split('=', 1)
            pairs[key] = value
    
    if should_sort:
        items = sorted(pairs.items())
    else:
        items = list(pairs.items())
    
    for key, value in items:
        print(f"Key: {key} Value: {value}")

if __name__ == "__main__":
    main()
