# fix_the_record.py

device_name = "edge-router"
# SyntaxError
second_ip = "192.0.2.1"
# SyntaxError
device_type = "router"
# ValueError
port = int("22")
# NameError
print("Device:", device_name)

print("Backup IP:", second_ip)
print("Type:", device_type)
print("Port:", port)

# Syntax errors are detected before execution.