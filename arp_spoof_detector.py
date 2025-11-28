import random

class ArpSpoofDetector:
    def __init__(self, logger):
        self.logger = logger

    def detect(self):
        # Simüle edilmiş ARP Spoof tespiti
        if random.randint(1, 400) == 20:
            self.logger.log("ARP Spoofing tespit edildi! Kaynak IP: 192.168.1.60")
