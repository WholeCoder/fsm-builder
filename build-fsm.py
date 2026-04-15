import argparse

def main():
    # Create the argument parser
    parser = argparse.ArgumentParser(description="Process some command-line arguments.")
    
    # Add arguments
    # parser.add_argument("args", nargs="*", help="Positional arguments to be printed")
    parser.add_argument("--excel", required=True, help="The name of the Excel file to process")
    
    # Parse the arguments
    args = parser.parse_args()
    
    # Print the Excel file name
    print(f"Excel file name: {args.excel}")
    
    # Check if any positional arguments are passed
    if args.excel:
        print("Command-line arguments:")
        print("excel:  ", args.excel)
    else:
        print("No command-line arguments provided.")

if __name__ == "__main__":
    main()