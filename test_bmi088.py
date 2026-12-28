
import time
from bmi088 import BMI088

with BMI088(i2c_bus=1) as imu:
    print("BMI088 initialized")

    while True:
        ax, ay, az = imu.read_accelerometer()
        gx, gy, gz = imu.read_gyroscope()
        temp = imu.read_temperature()

        print(
            f"ACC: {ax:+.3f}, {ay:+.3f}, {az:+.3f} g | "
            f"GYRO: {gx:+.3f}, {gy:+.3f}, {gz:+.3f} rad/s | "
            f"Temp: {temp:.2f} C"
        )

        time.sleep(0.5)
