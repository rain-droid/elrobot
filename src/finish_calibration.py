from config import get_bus , CALIBRATION_PATH as calibration_path
from lerobot.motors import MotorCalibration, SerialMotorsBus
from dataclasses import asdict
from typing import Dict
import json

def print_calibration(calibration):
    for joint, data in calibration.items():
        print(f"{joint}: {(data)}")

def record_ranges_of_motion(
        calibration: Dict[str, MotorCalibration], 
        bus: SerialMotorsBus = None
        ) -> Dict[str, MotorCalibration]:

    calibration_dict = {k: asdict(v) for k, v in calibration.items()}
    min, max = bus.record_ranges_of_motion(display_values=True)

    for joint, data in calibration_dict.items():
        offset = data.get("homing_offset", 0)

        """
        NormaCore uses 12 bit two complement representation for the homing offset.
        The motor uses 12 bit sign magnitude representation.
        """
        if offset < 0: 
            data["homing_offset"] = -2048 - offset

        data["range_min"] = min[joint]
        data["range_max"] = max[joint]

    calibration = {k: MotorCalibration(**v) for k, v in calibration_dict.items()}

    return calibration


try: 

    bus : SerialMotorsBus = get_bus()
    bus.connect()
    bus.disable_torque()

    with open ("calibration_backup.json", "r") as f:
        calibration = {k: MotorCalibration(**v) for k, v in json.load(f).items()}
    
    calibration = record_ranges_of_motion(calibration, bus=bus)

    with open (calibration_path, "w+") as f:
        calibration_dict = {k: asdict(v) for k, v in calibration.items()}
        print(f"Calibration data: {calibration_dict}")
        json.dump(calibration_dict, f, indent=4, default = asdict)

    before = bus.sync_read("Present_Position", normalize=False)
    bus.write_calibration(calibration)
    after = bus.sync_read("Present_Position", normalize=False)



    print_calibration(calibration)
    print(f"Before calibration:\n {before}")
    print(f"After calibration:\n {after}")

except Exception as e:
    print(f"Error while reading calibration: {e}")
finally:
    bus.disconnect()
