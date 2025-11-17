name = input("Enter Name:")
m1 = int(input("Enter Mark 1:"))
m2 = int(input("Enter Mark 2:"))
m3 = int(input("Enter Mark 3:"))

def marks(x):
    if x>=60:
        return "Good"
    elif x>=35:
        return "Pass"
    else:
        return "Fail"
	
    
total = (m1+m2+m3)/3
result = marks(total)

print("Student Name:", name)
print("Student Average Mark:", total)
print("Student Mark Result:", result)

