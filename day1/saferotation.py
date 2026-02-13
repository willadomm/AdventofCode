rotations = "day1/rotations.txt"

pointat = 50
counter = 0

with open(rotations, 'r') as file:
    for line in file:
        leftorright= line[0]
        number = int(line[1:])
        number = number % 100

        if leftorright == "L":
            pointat = pointat - number
            if pointat < 0:
                pointat = pointat + 100
        else:
            pointat = (pointat + number) % 100
        

        if pointat == 0:
            counter += 1
    
    print(counter)
        


        

