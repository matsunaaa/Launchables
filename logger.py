
import csv
import time
from pathlib import Path
from datetime import datetime, timezone

import board
from adafruit_bmp5xx import BMP5XX
from bmi088 import BMI088

OUTPUT_DIR = Path("logs")
DURATION = 60
SAMPLE_HZ = 10

HEADER = [
    "elapsed_s",
    "interval_ms",
    "pressure_hpa",
    "bmp_temp_c",
    "accel_x_g",
    "accel_y_g",
    "accel_z_g",
    "gyro_x_rad_s",
    "gyro_y_rad_s",
    "gyro_z_rad_s",
    "imu_temp_c",
    "status",
]


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now(timezone.utc)
    filename = timestamp.strftime(
        "bench_%Y%m%d_%H%M%S.csv"
    )
    path = OUTPUT_DIR / filename

    i2c = board.I2C()
    bmp = BMP5XX.over_i2c(i2c)

    period = 1 / SAMPLE_HZ

    print(f"Recording to {path}")

    with BMI088(i2c_bus=1) as imu:
        with path.open("w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(HEADER)

            start = time.monotonic()
            previous = start

            try:
                while time.monotonic() - start < DURATION:
                    now = time.monotonic()
                    elapsed = now - start
                    interval = (now - previous) * 1000
                    previous = now

                    try:
                        pressure = bmp.pressure
                        bmp_temp = bmp.temperature

                        ax, ay, az = imu.read_accelerometer()
                        gx, gy, gz = imu.read_gyroscope()

                        imu_temp = imu.read_temperature()

                        writer.writerow([
                            elapsed,
                            interval,
                            pressure,
                            bmp_temp,
                            ax, ay, az,
                            gx, gy, gz,
                            imu_temp,
                            "ok",
                        ])

                    except (OSError, ValueError) as error:
                        writer.writerow([
                            elapsed,
                            interval,
                            *([""] * 9),
                            type(error).__name__,
                        ])

                    file.flush()

                    remaining = period - (
                        time.monotonic() - now
                    )

                    if remaining > 0:
                        time.sleep(remaining)

            except KeyboardInterrupt:
                print("Stopped manually")

    print(f"Saved {path}")


if __name__ == "__main__":
    main()
