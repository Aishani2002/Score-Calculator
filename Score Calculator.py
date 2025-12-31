score = input("Enter Score: ")
try:
    iscore = float(score)
    if(iscore < 1 and iscore > 0):
        if (iscore>=0.9):
            print("A")
        elif (iscore>=0.8):
            print("B")
        elif (iscore>=0.7):
            print("C")
        elif (iscore>=0.6):
            print("D")
        elif (iscore<0.6):
            print("F")
    
    else:
        print("Error, enter number between 0 and 1")

except:
      print("Error, must enter number")