from devices.iot_devices import initialize_devices, RogueDevice

devices = initialize_devices()
for device in devices:
    print(device.generate_data())

print("\n--- Rogue Device ---")
rogue = RogueDevice()
print(rogue.generate_data())