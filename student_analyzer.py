import numpy as np
marks=np.array([[20,   30,  40],[30,   40,  50],[90,   12,  56],[100,   88,  90],[55,   67,  89]])
subjects = ["Math", "Science", "English"]
students=["rimsha","ayesha","ali","sagar","roman"]
average=np.mean(marks,axis=1)
for i in range(5):
    print(students[i],"average is:",average[i])
print("the highest percentage is:",average.max()) 
print("the lowest percentage is:",average.min()) 
for i in range(5):
    if average[i] > 50:
        print(students[i], "→ Pass")
    else:
        print(students[i], "→ Fail")