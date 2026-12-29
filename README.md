# Pico 2 W Rogue Access Point Detector

Watches for unfamiliar access points using my Wi-Fi network's name.

## How it works
- Learns trusted access points at startup
- Scans for new ones with the same network name
- Turns on the LED and logs an alert
- Rates alerts by severity: open access points are HIGH, password-protected ones are MEDIUM

## How to run
1. Save a secrets.py file on the Pico containing WIFI_NAME.
2. Run rogue_detector.py in Thonny.

## Skills demonstrated
- Investigated a false positive and traced it to my Wi-Fi extender
- Tested detection with a phone hotspot using my network name
- Added severity ratings to help prioritize alerts

## Limitations
It can miss a fake that copies a trusted hardware address, trusts whatever is present at startup, and only scans 2.4 GHz.
The HIGH (open) alert has not been tested yet.
