import sys

if len(sys.argv) < 2:
    print("Too few coomand-line arguments")
    sys.exit(1)
elif len(sys.argv) > 2:
    print("Too many coomand-line arguments")
    sys.exit(1)
elif len(sys.argv) == 2 and sys.argv[1][-3:] == ".py":
    try:
        counter = 0
        with open(sys.argv[1]) as f:
            reader = f.readlines()
            for line in reader:
                line = line.strip()
                if line != "" and not line.startswith("# "):
                    counter += 1
        print(counter)
    except FileNotFoundError:
        print("File does not exist")
        sys.exit()
else:
    print("Not a Python file")
    sys.exit(1)
