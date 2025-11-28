import os

class Firewall:
    def block_ip(self, ip):
        print(f"[!] IP engelleniyor: {ip}")
        os.system(f"sudo iptables -A INPUT -s {ip} -j DROP")
