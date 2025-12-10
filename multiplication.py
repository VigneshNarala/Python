A = [[1,2],
     [3,4]]
B = [[1,2],
     [3,4]]
Result  = [[0,0],
           [0,0]]
for m in range(len(A)):
    for n in range(len(B[0])):
        for k in range(len(B)):
          Result[m][n]+= A[m][k]*B[k][n]
print("Multiplication of A and B: ")
for res in Result:
   print(res) 