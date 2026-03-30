from robo import Robot, ServiceRobot

robot1 = Robot("XJ-9", "Industrial", 10.0)
service_robot1 = ServiceRobot("Helper-2000", "Service", 8.0)


print(f"Robot - Тип: {robot1.gettype()}, Батарея: {robot1.getbattery()}")
print(f"ServiceRobot - Тип: {service_robot1.gettype()}, Батарея: {service_robot1.getbattery()}")



print(f"Robot battery: {robot1.getbattery()} часов")
print(f"ServiceRobot battery: {service_robot1.getbattery()} часов")


robot1.recharge(2)
service_robot1.recharge(2)


print(f"Robot battery: {robot1.getbattery()} часов")
print(f"ServiceRobot battery: {service_robot1.getbattery()} часов")


print(f"\nПервая буква типа Robot: {robot1.get_type_initial()}")
print(f"Первая буква типа ServiceRobot: {service_robot1.get_type_initial()}")



print(robot1)
print(service_robot1)