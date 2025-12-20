from gpiozero import DistanceSensor, LED
from time import sleep

# Ultrasonic sensor: trigger on GPIO23, echo on GPIO24
sensor = DistanceSensor(echo=24, trigger=23, threshold_distance=0.2)  # 20 cm threshold (adjust as needed)

# Traffic Light LEDs
red_led = LED(17)
green_led = LED(27)

print("System ready! Monitoring for products...")

# Start with green ON (no product)
green_led.on()
red_led.off()

try:
    while True:
        distance_m = sensor.distance  # Current distance in meters
        print(f"Distance: {distance_m:.2f} m")
        
        if distance_m < sensor.threshold_distance:  # Product near
            red_led.on()
            green_led.off()
            print("Product DETECTED → Red Light ON")
        else:  # No product
            red_led.off()
            green_led.on()
            print("Available → Green Light ON")
        
        sleep(0.5)  # Check twice per second

except KeyboardInterrupt:
    print("\nStopped by user")

finally:
    print("Cleaning up GPIO...")
    red_led.off()
    green_led.off()
    sensor.close()       # Releases GPIO23 + GPIO24
    red_led.close()      # Releases GPIO17
    green_led.close()    # Releases GPIO27
    print("GPIO cleanup complete.")


