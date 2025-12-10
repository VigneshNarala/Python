def sort_words_in_file(source_file, output_file): 
    try: 
        with open(source_file, 'r') as file: 
            words = file.read().split()  
            sorted_words = sorted(i.lower() for i in words) 
        with open(output_file, 'w') as file: 
            for word in sorted_words: 
                file.write(word + '\n') 
                print(f"Sorted words have been written to '{output_file}'.") 
    except Exception as e: 
        print(f"An error occurred: {e}") 
source_file = 'Python.txt' 
output_file = 'new doc.txt' 
sort_words_in_file(source_file, output_file)