import sys
import time
from machine import Pin
import uselect

led = Pin(2, Pin.OUT)
led.value(0)

start_ms = time.ticks_ms()
last_telemetry_ms = start_ms
poll = uselect.poll()
poll.register(sys.stdin, uselect.POLLIN)

print("[BOOT] Firmware v1.0.0 initialized")
print("[HW] GPIO2 LED ready")
print("[STATUS] Device ready on UART")

while True:
  now_ms = time.ticks_ms()
  if time.ticks_diff(now_ms, last_telemetry_ms) >= 2000:
    last_telemetry_ms = now_ms
    uptime_s = time.ticks_diff(now_ms, start_ms) // 1000
    print(f"[TELEMETRY] uptime_s={uptime_s} led={led.value()} status=OK")

  if poll.poll(50):
    line = sys.stdin.readline()
    if line:
      cmd = line.strip()
      if cmd == "PING":
        print("[CMD_RESP] PONG")
      elif cmd == "LED_ON":
        led.value(1)
        print("[CMD_RESP] LED=1")
      elif cmd == "LED_OFF":
        led.value(0)
        print("[CMD_RESP] LED=0")
      elif cmd:
        print(f"[CMD_ERR] UNKNOWN_CMD:{cmd}")