import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--sort', action='store_true', help='Sort output by key')
    parser.add_argument('pairs', nargs='*', help='Key=value pairs')
    
    args = parser.parse_args()
    
    pairs_dict = {}
    for pair in args.pairs:
        if '=' in pair:
            key, value = pair.split('=', 1)
            pairs_dict[key] = value
    
    if args.sort:
        items = sorted(pairs_dict.items())
    else:
        items = list(pairs_dict.items())
    
    for key, value in items:
        print(f"Key: {key} Value: {value}")

if __name__ == "__main__":
    main()
