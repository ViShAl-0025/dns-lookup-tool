import socket

website = input("Enter website name: ")

try:
    ip_address = socket.gethostbyname(website)

    print(f"\nWebsite: {website}")
    print(f"IP Address: {ip_address}")

except socket.gaierror:
    print("\nInvalid website or unable to resolve.")