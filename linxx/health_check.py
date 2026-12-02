import psutil

thresold = float(input("Enter your limit"))

for i in range(8):
    cpu = psutil.cpu_percent(interval=2)
    
    if(thresold <= cpu ):
        print("System is healthy")

    else:
        print("It is unhealthy")
