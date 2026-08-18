num_cities=int(input("Enter number of cities : "))
city_name=[]
for x in range(num_cities):
    city=input(f"Enter name of city {x+1} : ")
    city_name.append(city)
matrix=[[float('inf') for _ in range(num_cities)] for _ in range(num_cities)]
num_roads=int(input("Enter number of roads : "))
for r in range(num_roads):
    print(f"Road {r+1}")
    for idx,name in enumerate(city_name):
        print(f"[{idx}] {name}")
    src=int(input("Enter index of the starting city : "))
    dest=int(input("Enter index of the destination city : "))
    dist=float(input("Enter the distance of this road : "))
    matrix[src][dest]=dist
    matrix[dest][src]=dist
for i in range(num_cities):
    for j in range(num_cities):
        if (i==j):
            matrix[i][j]=0
for k in range(num_cities):
    for i in range(num_cities):
        for j in range(num_cities):
            if (matrix[i][k]+matrix[k][j]<matrix[i][j]):
                matrix[i][j]=matrix[i][k]+matrix[k][j]
for idx,name in enumerate(city_name):
    print(f"[{idx}] {name}")
start=int(input("Enter index of the starting city : "))
end=int(input("Enter index of the ending city : "))
if (matrix[start][end]==float('inf')):
    print("No valid route available!")
else:
    print(f"Shortest distance between the two cities is {matrix[start][end]} units")
