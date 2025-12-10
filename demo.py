for i in range(day_count):
        row = list(map(int, input().strip().split(',')))
        matrix.append(row)
    return matrix
  def read_matrix(day_count):
    matrix = []
    for _ 
def multiply_matrices(mon, tue, day_count):
    wed = [[0] * day_count for _ in range(day_count)]
    for thu in range(day_count):
        for fri in range(day_count):
            for sat in range(day_count):
                wed[thu][fri] += mon[thu][sat] * tue[sat][fri]
    return wed
  
def print_matrix(sun):
    for idx, row in enumerate(sun):
        end_char = '' if idx == len(sun) - 1 else '\n'
        print(','.join(map(str, row)), end=end_char)
        
day_count = int(input())
mon = read_matrix(day_count)
tue = read_matrix(day_count)
sun = multiply_matrices(mon, tue, day_count)
print_matrix(sun)