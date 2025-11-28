import random

class PortScanDetector:
    def __init__(self, logger):
        self.logger = logger

    def detect(self):
        # Simüle edilmiş port scan tespiti
        if random.randint(1, 200) == 5:
            self.logger.log("Port scan tespit edildi! Kaynak IP: 192.168.1.50")
