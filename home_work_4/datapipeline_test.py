from datapipeline import DataPipeline

dp1 = DataPipeline("et1", "db", "cloud")
dp2 = DataPipeline("backup", "local", "cloud")

dp1.start()
dp2.transfer("records")

print("Destination:", dp1.destination)
print("dp1.destination == dp2.destination:", dp1.destination == dp2.destination)
