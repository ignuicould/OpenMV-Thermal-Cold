import sensor
import image
import time
import display

# Initialize the thermal sensor
# Note: Lepton 2 is typically 80x60.
sensor.reset()
sensor.set_pixformat(sensor.GRAYSCALE)
sensor.set_framesize(sensor.QQVGA) # 160x120 - closest to LCD while keeping Lepton aspect
sensor.skip_frames(time=2000)
sensor.set_auto_gain(False)
sensor.set_auto_whitebal(False)

# Initialize the LCD Shield
# default is 128x160.
lcd = display.SPIDisplay()

MAX_VALUE = 65
MIN_POPULATION = 10
UPDATE_INTERVAL = 5  # seconds

lowest_value = None
last_update = time.ticks_ms() - UPDATE_INTERVAL * 1000

# Constants for detection
FRAME_WIDTH = sensor.width()
FRAME_HEIGHT = sensor.height()
FRAME_AREA = FRAME_WIDTH * FRAME_HEIGHT
MAX_BLOB_AREA = FRAME_AREA * 0.2

while True:
    img = sensor.snapshot()
    now = time.ticks_ms()

    # Update lowest pixel value logic (using get_statistics for performance)
    if time.ticks_diff(now, last_update) >= UPDATE_INTERVAL * 1000:
        stats = img.get_statistics()
        lowest_value = stats.min()
        last_update = now

    # Find blobs for the cold range [45, 65]
    # We find these while in GRAYSCALE for better performance
    blobs = img.find_blobs([(45, 65)], pixels_threshold=MIN_POPULATION, area_threshold=MIN_POPULATION)

    # Convert to RGB565 to allow blue coloring
    img = img.to_rgb565()

    for blob in blobs:
        if blob.pixels() > MAX_BLOB_AREA:
            continue

        # Draw the blue object "layering"
        # We iterate over the blob's bounding box and color pixels that fall within the threshold
        x, y, w, h = blob.rect()
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                # get_pixel on an RGB565 image returns a (r, g, b) tuple
                # We calculate the brightness/grayscale equivalent to check if it's the cold object
                pixel = img.get_pixel(xx, yy)
                # Since it was originally grayscale, r, g, and b are roughly equal
                brightness = pixel[0]

                if 45 <= brightness <= 65:
                    # Apply the blue tint/layer
                    img.set_pixel(xx, yy, (0, 0, 255))

    # Draw info on top of the processed frame
    img.draw_string(5, 5, "Cold Spot Search", color=(255, 255, 255))
    if lowest_value is not None:
        img.draw_string(5, 15, "Min: %d" % lowest_value, color=(0, 255, 0))

    # Scale and display to LCD
    lcd.write(img)
