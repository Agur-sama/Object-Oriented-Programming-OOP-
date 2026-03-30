from soketpool import SocketPool


sockets = [SocketPool(8000 + i) for i in range(22)]
print(f"Создано соxкетов: {len(SocketPool.active_sockets())}")

try:
    SocketPool(8022)
except RuntimeError as e:
    print("Ошибка:", e)

for i in range(11):
    del sockets[0]

print(f"После удаления осталось сокетов: {len(SocketPool.active_sockets())}")

new_sockets = [SocketPool(8022 + i) for i in range(11)]

for s in new_sockets:
    print("Создан сокет на порту:", s.port)

print(f"Всего активных сокетов: {len(SocketPool.active_sockets())}")
