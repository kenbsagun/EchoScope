import serial
import math


#MY connection to the Metro M0 Express board, at 115200 Baud (Connection Rate) - 1 second timeout to give it time to read
connection = serial.Serial("COM5", 115200, timeout=1)



while True:
    line = connection.readline().decode().strip()

    if line == "":
        continue

    angle , distance = line.split(",") 
    
    angle = float(angle)

    angle_radians = math.radians(angle)

    distance = float(distance)

    print(f"The angle in degrees is: {angle}")
    print(f"The angle in radians is: {round(angle_radians, 2)}")
    print(f"The distance in centimeters is {distance}")

