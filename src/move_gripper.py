import config
from lerobot.motors import SerialMotorsBus
import time



def move_gripper():
    bus : SerialMotorsBus = config.get_bus()
    try: 
        bus.connect()
        print("connected")

        bus.disable_torque()
        bus.calibration = bus.read_calibration()

        bus.write("Torque_Limit","gripper",300)
        bus.write("Goal_Velocity", "gripper", 300)
        bus.write("Acceleration","gripper", 20)

        present_position = bus.sync_read("Present_Position", "gripper")
        bus.sync_write("Goal_Position", present_position)
        print(f"Present Position:\n {present_position}")

        bus.enable_torque("gripper")

        for absolute_position in [10,60,30]:
            prev_position = bus.sync_read("Present_Position", "gripper")
            bus.write("Goal_Position","gripper", absolute_position)
            time.sleep(3)
            print(
                f"Goal Position:\n {absolute_position}\n"
                f"Previous Position:\n{prev_position}"
                )



    except Exception as e: 
        print(e)

    finally:
        bus.disconnect()
        print("disconencting")

if __name__ == "__main__":
    try:
        move_gripper()
    except KeyboardInterrupt: 
        print("xie xie!")