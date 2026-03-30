from last import Queue
queue = Queue(enqueue_negated=True)

queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
queue.enqueue(40)

print("Current Queue:", queue.get_queue())

dequeued_item = queue.dequeue()
print("Dequeued item:", dequeued_item)

print("Updated Queue:", queue.get_queue())
