def count_file_contents(python): 
    try: 
        with open(python,'r') as file: 
            content = file.read()
            num_characters = len(content) 
            num_words = len(content.split()) 
            num_lines = content.count('\n') + 1 if content else 0  
        print("Characters:",num_characters) 
        print("Words:",num_words) 
        print("Lines:",num_lines) 
    except Exception as e: 
         print(f"An error occurred: {e}") 
count_file_contents('python.txt')