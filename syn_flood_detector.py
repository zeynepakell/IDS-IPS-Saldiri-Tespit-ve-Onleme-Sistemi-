import random

class SynFloodDetector:
    def __init__(self, logger):
        self.logger = logger

    def detect(self):
        # Simüle edilmiş SYN Flood tespiti
        if random.randint(1, 300) == 10:
            self.logger.log("SYN Flood saldırısı tespit edildi! Kaynak IP: 192.168.1.48")
