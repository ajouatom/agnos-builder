# Carrot AGNOS 20.8 Bluetooth trial

Upstream builder 65b6cbf5e23514a2fed1c1ee79687364fda1e150 pins kernel
17cbf506c481e84827f309d5f55f7df71a0694f7. This ports the original Carrot
19.8 BT1 radio and USB-PD v3 patches to the root overlay. The radio resolves
the active slot from sysfs because boot.sh omits Bluetooth partition links.
Its absence does not delay boot on other devices. The C3 image retains its
PCIe patch and legacy firmware. The C3X/C4 manifest uses upstream 20.8
firmware. This workflow builds verification artifacts only.

Bluetooth port attribution:


- Kernel Bluetooth changes from firestar5683/agnos-kernel-sdm845
  `4ee6b71b8ab9a461248985470726f5917943bc91`, excluding its PCIe/NVMe changes.
- Radio startup adapted from firestar5683/agnos-builder
  `75f04905701f905bf43e60cbf4cfb713039e3f0d`.

Includes native WCN3990 UART enablement, firmware download/baudrate support,
classic HID, BLE HID, RFCOMM, secure pairing crypto, BlueZ and persistent bonds.
Bluetooth firmware is read from the existing active-slot firmware partition;
this release does not flash either Bluetooth firmware partition.
GPS keeps ttyHS0; Bluetooth uses ttyHS1. No USB Bluetooth dongle is required.
USB Bluetooth adapters, audio routing, phone application protocols, and mapping
remote buttons to vehicle commands are outside this bring-up trial.

The radio is opt-in. With the vehicle offroad, on the test device only:

```sh
sudo install -d -m 700 /data/bluetooth
sudo touch /data/bluetooth/ENABLED
sudo systemctl start carrot-bluetooth-radio
bluetoothctl show
bluetoothctl --timeout 15 scan on
```

Pair only the accessory chosen by the user using interactive `bluetoothctl`:
`agent KeyboardDisplay`, `default-agent`, `pair <address>`, `trust <address>`,
`connect <address>`. Do not auto-accept arbitrary incoming pairing requests.
Verify HID input with `evtest`, BLE with `btmgmt info`, then test reboot and
restart persistence. A phone's Bluetooth menu pairing does not implement a
phone-control application protocol.

To opt out, remove only `/data/bluetooth/ENABLED` and stop
`carrot-bluetooth-radio.service`; existing bonds remain saved.
Build success on both image variants is not C3/C3X hardware validation.
