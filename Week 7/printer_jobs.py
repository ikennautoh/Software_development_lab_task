from collections import deque

# Create an empty queue
queue = deque()

# Add 10 printing jobs to the queue
for i in range(1, 11):
    queue.append(i)

# Print the jobs in order
while queue:
    print("Printing job:", queue.popleft())