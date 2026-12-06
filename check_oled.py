from machine import Pin, I2C
import ssd1306

# Use Hardware I2C(0) at a slower 100kHz speed for cleaner signal over jumper wires
i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=100000)
found = i2c.scan()
print("Detected addresses:", [hex(a) for a in found])

# Force standard SSD1306 address 0x3C if 0x3c is in the list
if 0x3C in found:
    oled = ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3C)
    oled.fill(0)
    oled.text("OLED WORKING!", 12, 24)
    oled.show()