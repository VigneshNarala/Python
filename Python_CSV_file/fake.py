def print_line_in_rev(python):
    try:
        with open(python,'r') as f:
            for i in f:
                print(i.rstrip()[::-1])
    except Exception as e:
        print("Does not exist")
print_line_in_rev('python.txt')