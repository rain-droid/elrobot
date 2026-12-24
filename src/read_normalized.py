from timeit import __all__

import config 

import time


bus = config.get_bus()


FREQUENCY = 5 # Hz

if __name__ == "__main__":
    print("Starting motor reading...")

    try: 
        bus.connect()
        bus.disable_torque()
        bus.calibration = bus.read_calibration()

        while True: 
            read = bus.sync_read("Present_Position")
            print(read)
            time.sleep(1/FREQUENCY) 
    except KeyboardInterrupt:
        print("Arigato gozaimasu! Closing connection to motors...")
    finally: 
        bus.disconnect()