from config import get_bus
import json 
from dataclasses import asdict

try: 
    bus = get_bus()
    bus.connect()

    with open ("calibration_backup.json", "w+") as f:
        calibration_data = bus.read_calibration()
        print(f"Calibration data: {calibration_data}")
        json.dump(calibration_data, f, indent=4, default = asdict)

    record = bus.record_calibration("position", full_turn_motors=[])
    print(f"Calibration record: {record}")

    write = bus.write_calibration(record)

    with open ("calibration_record.json", "w+") as f:
        json.dump(record, f, indent=4, default = asdict)

    print(f"Calibration write: {write}")

except Exception as e:
    print(f"Error while calibrating: {e}")

finally:
    bus.disconnect()