
port_bits = 16
ipv4_bits = 32

possible_ports = 2 ** port_bits
highest_port = possible_ports - 1
possible_ipv4 = 2 ** ipv4_bits

print(f"Possible ports: {possible_ports}")
print(f"Highest port: {highest_port}")
print(f"Possible IPv4 addresses: {possible_ipv4}")

# References: RFC 9293 and RFC 791.