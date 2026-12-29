import network, secrets, binascii
from time import sleep, localtime
from machine import Pin

led = Pin("LED", Pin.OUT)
led.off()
wlan = network.WLAN(network.STA_IF)
wlan.active(True)

def find():
    found = {}
    for net in wlan.scan():
        if net[0].decode() == secrets.WIFI_NAME:
            found[binascii.hexlify(net[1], ":").decode()] = (net[3], net[4])
    return found

trusted = set()
for i in range(10):
    trusted |= set(find())
    sleep(3)
while not trusted:
    trusted = set(find())
print("Learned", len(trusted), "trusted access point(s). Watching...")
print("Trusted:", trusted)

seen = set()
while True:
    for ap, (signal, security) in find().items():
        if ap not in trusted and ap not in seen:
            level = "HIGH (open)" if security == 0 else "MEDIUM (protected)"
            t = localtime()
            entry = "{:02d}:{:02d} {} ROGUE AP {} signal {}".format(
                t[3], t[4], level, ap, signal)
            print(entry)
            with open("rogue.txt", "a") as f:
                f.write(entry + "\n")
            seen.add(ap)
            led.on()
    sleep(5)