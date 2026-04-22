import matplotlib.pyplot as plt

normal_latency = []

with open("latency.txt", "r") as f:
    for line in f:
        line = line.strip()
        if line:
            normal_latency.append(float(line))

messages = list(range(1, len(normal_latency) + 1))

plt.plot(messages, normal_latency, marker='o', label="Normal Chat")

plt.xlabel("Message Number")
plt.ylabel("Latency (ms)")
plt.title("Normal Chat Latency")
plt.legend()
plt.grid()

plt.show()