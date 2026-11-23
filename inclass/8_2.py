
import threading

def add_range(index, start, end, results):
    results[index] = sum(range(start, end + 1))

ranges = [
    [10, 20],
    [1, 5],
    [70, 80],
    [27, 92],
    [0, 16]
]

results = [0] * len(ranges)
threads = []

for i, (start, end) in enumerate(ranges):
    t = threading.Thread(target=add_range, args=(i, start, end, results))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

print(results)
print(sum(results))
