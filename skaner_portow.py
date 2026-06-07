import socket

def scan_ports(host, start_port, end_port):
    print(f"skanowanie hosta {host}")
    print(f"zakres portow {start_port}-{end_port}\n")

    open_ports = []
    for port in range(start_port, end_port + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)

        result = sock.connect_ex((host, port))

        if result == 0:
            print(f"port {port}: otwarty")
            open_ports.append(port)
        sock.close()

    print("\npodsumowanie:")
    if open_ports:
        print("otwarte porty:", ", ".join(map(str, open_ports)))
    else:
        print("nie znaleziono otwartych portow")

if __name__ == "__main__":
    host = input("podaj adres ip: ")
    start_port = int(input("podaj port poczatkowy: "))
    end_port = int(input("podaj port koncowy: "))
    scan_ports(host, start_port, end_port)