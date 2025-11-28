from detectors.port_scan_detector import PortScanDetector
from detectors.syn_flood_detector import SynFloodDetector
from detectors.arp_spoof_detector import ArpSpoofDetector
from logger import Logger

logger = Logger()

def main():
    print("Mini IDS/IPS Sistemi Başlatılıyor...\n")

    port_scan = PortScanDetector(logger)
    syn_flood = SynFloodDetector(logger)
    arp_spoof = ArpSpoofDetector(logger)

    print("Ağ trafiği izleniyor...\n")

    while True:
        port_scan.detect()
        syn_flood.detect()
        arp_spoof.detect()

if __name__ == "__main__":
    main()
