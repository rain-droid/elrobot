from lerobot.motors import Motor, MotorNormMode, SerialMotorsBus

__all__ = [
    "MOTOR_MODEL", "BUS_PORT", "MOTORS", "get_bus", "CALIBRATION_PATH"
    ]

MOTOR_MODEL = "sts3215"
BUS_PORT = "/dev/cu.usbmodem5B901499261"
CALIBRATION_PATH = "calibration_normacore.json"


MOTORS = {
    "joint_1" : Motor(
        id=1, 
        model=MOTOR_MODEL, 
        norm_mode=MotorNormMode.RANGE_M100_100 
        ), 
    "joint_2" : Motor(
        id=2, 
        model=MOTOR_MODEL, 
        norm_mode=MotorNormMode.RANGE_M100_100
        ),
    "joint_3" : Motor(
        id=3,
        model=MOTOR_MODEL,
        norm_mode=MotorNormMode.RANGE_M100_100
        ),
    "joint_4" : Motor(
        id=4,
        model=MOTOR_MODEL,
        norm_mode=MotorNormMode.RANGE_M100_100
        ),
    "joint_5" : Motor(
        id=5,
        model=MOTOR_MODEL,
        norm_mode=MotorNormMode.RANGE_M100_100
        ),
    "joint_6" : Motor(
        id=6,
        model=MOTOR_MODEL,
        norm_mode=MotorNormMode.RANGE_M100_100
        ),
    "joint_7" : Motor(
        id=7,
        model=MOTOR_MODEL,
        norm_mode=MotorNormMode.RANGE_M100_100
        ),
    "gripper" : Motor(
        id=8,
        model=MOTOR_MODEL,
        norm_mode=MotorNormMode.RANGE_0_100
        ),
}

def get_bus(motors=MOTORS, port=BUS_PORT):
    return SerialMotorsBus(port=port, motors=motors)