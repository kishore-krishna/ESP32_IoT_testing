import time
import serial

ser = serial.Serial("COM12", 115200, timeout=2)
time.sleep(2)

# Reset board via DTR to capture boot logs
ser.setDTR(False)
time.sleep(0.1)
ser.setDTR(True)

deadline = time.time() + 6
while time.time() < deadline:
  line = ser.readline().decode("utf-8", errors="ignore").strip()
  if line:
    print("LOG:", line)

ser.write(b"PING\n")
time.sleep(0.2)
while ser.in_waiting:
  print("RESP:", ser.readline().decode("utf-8", errors="ignore").strip())

ser.close()