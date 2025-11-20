num = int(input("Enter the amount of walls in the room "))
if num <= 3:
    print("There has to be at list 3 walls in the room ")
else:
    height = int(input("Enter the height of the wall "))
    length = int(input("Enter the length of the wall "))
    width = int(input("Enter the width of the wall "))
    area = height * (length + width) * 2

print ("The area of the room  is", area)