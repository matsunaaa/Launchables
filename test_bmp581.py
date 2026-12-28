
import time
import board
from adafruit_bmp5xx import BMP5XX

i2c = board.I2C()
bmp = BMP5XX.over_i2c(i2c)

print("BMP581 initialized")

while True:
    if bmp.data_ready:
        print(
            f"Pressure: {bmp.pressure:.3f} hPa | "
            f"Temperature: {bmp.temperature:.2f} C"
        )

    time.sleep(1)
