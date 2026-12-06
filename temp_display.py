import time
from machine import Pin, SoftI2C
import dht
import ssd1306

# 1. Initialize I2C and SSD1306 OLED (128x64)
i2c = SoftI2C(scl=Pin(22), sda=Pin(21), freq=400000)
devices = i2c.scan()
print("I2C devices found:", [hex(d) for d in devices])

oled = ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3C)

# 2. Initialize DHT11 sensor
sensor = dht.DHT11(Pin(4))

while True:
    try:
        # DHT11 needs at least ~1-2 seconds between reads
        sensor.measure()
        temp_c = sensor.temperature()
        humidity = sensor.humidity()

        print(f"Temp: {temp_c} C | Humidity: {humidity}%")

        # Update OLED display
        oled.fill(0)
        oled.text("DHT11 Monitor", 0, 0)
        oled.hline(0, 12, 128, 1)
        oled.text(f"Temp: {temp_c} C", 0, 24)
        oled.text(f"Hum : {humidity} %", 0, 40)
        oled.show()

    except OSError as e:
        print("DHT11 read error:", e)
        oled.fill(0)
        oled.text("DHT11 Monitor", 0, 0)
        oled.text("Read error...", 0, 24)
        oled.show()

    time.sleep(2)