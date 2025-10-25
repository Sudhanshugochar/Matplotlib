import matplotlib.pyplot as plt

x = ['mon','tue','wed','thus','fri']
y = [10,15,7,20,12]

plt.plot(x,y)

plt.title("Bakery sales this week")

plt.xlabel("Days of week")
plt.ylabel("Sales of the week")

plt.savefig("sales.png",dpi =)

plt.show()