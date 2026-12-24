import config
from lerobot.motors  import SerialMotorsBus





def hold_arm():
    bus : SerialMotorsBus = config.get_bus()

    try: 
        bus.connect()
        print("connected")

        bus.disable_torque()
        bus.calibration = bus.read_calibration()

        bus.sync_write("Torque_Limit", 500)
        bus.sync_write("Goal_Velocity", 300)
        bus.sync_write("Acceleration", 20)

        input("hold arm in position and press enter if you're done")

        goal_position = bus.sync_read("Present_Position")
        print(f"Goal Position: {goal_position}")
        bus.sync_write("Goal_Position",goal_position)

        bus.enable_torque()

        input("hold arm and press enter sucht that it won't fall")

    except Exception as e:
        print(e)
    finally:
        bus.disconnect()
        print("disconnected")
    

if __name__ == "__main__":
    try:
        hold_arm()
    except KeyboardInterrupt:
        print("hen gaoxing!")