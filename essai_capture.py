from scapy.all import sniff, conf

print(conf.ifaces)   # liste des interfaces vues par Scapy
sniff(count=5, prn=lambda p: print(p.summary()))