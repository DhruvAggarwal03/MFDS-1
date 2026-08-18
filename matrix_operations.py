def mat_printer(mat,m,n):
    for i in range(m):
        for j in range(n):
            print(mat[i][j],end=" ")
        print(" ")
def multiplication(mat1,mat2,m1,n1,m2,n2):
    if (n1!=m2):
        print("Matrix multiplication cannot happen")
        return
    result=[[0 for _ in range(n2)] for _ in range(m1)]
    for i in range(m1):
        for j in range(n2):
            for k in range(n1):
                result[i][j]+=mat1[i][k]*mat2[k][j]
    mat_printer(result,m1,n2)
def transpose(mat,m,n):
    result=[[0 for _ in range(m)] for _ in range(n)]
    for i in range(m):
        for j in range(n):
            result[j][i]=mat[i][j]
    mat_printer(result,n,m)
def scaler(mat,k,m,n):
    result=[[0 for _ in range(n)] for _ in range(m)]
    for i in range(m):
        for j in range(n):
            result[i][j]=mat[i][j]*k
    mat_printer(result,m,n)
def trace(mat):
    m=len(mat)
    result=0
    for i in range(m):
        result+=mat[i][i]
    print(result)
def addition(mat1,mat2,m,n):
    result=[[0 for _ in range(n)] for _ in range(m)]
    for i in range(m):
        for j in range(n):
            result[i][j]=mat1[i][j]+mat2[i][j]
    mat_printer(result,m,n)
def subtraction(mat1,mat2,m,n):
    result=[[0 for _ in range(n)] for _ in range(m)]
    for i in range(m):
        for j in range(n):
            result[i][j]=mat1[i][j]-mat2[i][j]
    mat_printer(result,m,n)
def determinant(mat):
    m=len(mat)
    if (m==1):
        return mat[0][0]
    det=0
    for j in range(m):
        minor=[]
        for i in range(1,m):
            temp=[]
            for k in range(m):
                if k!=j:
                    temp.append(mat[i][k])
            minor.append(temp)
        det+=((-1)**j)*mat[0][j]*determinant(minor)
    return det
def adjoint(mat):
    m=len(mat)
    result=[[0 for _ in range(m)] for _ in range(m)]
    for i in range(m):
        for j in range(m):
            minor=[]
            for a in range(m):
                if (a==i):
                    continue
                temp=[]
                for b in range(m):
                    if (b!=j):
                        temp.append(mat[a][b])
                minor.append(temp)
            det=determinant(minor)
            result[j][i]=((-1)**(i+j))*det
    return result
def inverse(mat):
    adj=adjoint(mat)
    det=determinant(mat)
    if (det==0):
        print("Inverse not possible")
        return
    x=1/det
    scaler(adj,x,len(mat),len(mat))
mat1=[[1,2,3],[4,5,6],[7,8,10]]
mat2=[[1,2,3],[4,5,6],[7,8,9]]
print("Matrix Multiplication")
multiplication(mat1,mat2,3,3,3,3)
print("Transpose")
transpose(mat2,3,3)
print("Scaler Multiplication")
scaler(mat1,10,3,3)
print("Trace")
trace(mat1)
print("Addition")
addition(mat1,mat2,3,3)
print("Subtraction")
subtraction(mat1,mat2,3,3)
print("Determinant")
print(determinant(mat1))
ADJ=adjoint(mat1)
print("Adjoint")
mat_printer(ADJ,3,3)
print("Inverse")
inverse(mat1)
