import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('numbers', nargs='*', type=int, help='Two integer numbers to sum')
    
    try:
        args = parser.parse_args()
        
        if len(args.numbers) == 0:
            print("NO PARAMS")
        elif len(args.numbers) == 1:
            print("TOO FEW PARAMS")
        elif len(args.numbers) == 2:
            result = args.numbers[0] + args.numbers[1]
            print(result)
        else:
            print("TOO MANY PARAMS")
            
    except SystemExit:
        print("NO PARAMS")
    except Exception as e:
        print(type(e).__name__)

if __name__ == "__main__":
    main()
