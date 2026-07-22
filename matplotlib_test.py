import matplotlib.pyplot as plt
import serial
import time

plt.style.use('_mpl-gallery')
plt.ion()

connection = serial.Serial("COM5", 115200, timeout=1)

x_data = []
y_data = []

graph = plt.plot([] , [] , "x", markeredgewidth=10)[0]
plt.xlim(0, 185)
plt.ylim(0,500)
plt.tight_layout() 



while True:
   line = connection.readline().decode().strip()

   if not line:
         plt.pause(1)
         continue

   try:

    distance, angle = line.split(",")
    d = float(distance)
    a = int(angle)
   except ValueError:
      print("Data not plotted because: ", line)
      continue
   

   
   print(d , a)
      
   x_data.append(d)
   y_data.append(a)

   graph.set_xdata(y_data)
   graph.set_ydata(x_data)

   plt.show()

   plt.pause(1)
