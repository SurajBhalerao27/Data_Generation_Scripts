# ---------------------------------------------------------
# simBatchGenerator.py — SIM Batch CSV Generator
# ---------------------------------------------------------
import csv
import os
from datetime import datetime
import data

# Static configurations
CARD_STATUS = "Active"
VEHICLE_MODEL = "COMM"
DEVICE_MODEL = "AEPL051400"
DEALER_STATE_DEFAULT = "Maharashtra"


def generate_sim_batch_csv(num_records: int = 5, output_dir: str = "output"):
    """
    Generates a SIM batch CSV file using deterministic data from data.py.
    Columns: UIN, VIN, ICCID, IMEI, cardStatus, deviceModel, bootstrapExpiryDate,
             dealerState, vehicleModel, vehicleDispatchDate.
    """

    dataset = data.get_all_data()
    os.makedirs(output_dir, exist_ok=True)

    date_str = datetime.today().strftime("%Y%m%d")
    output_file = os.path.join(output_dir, f"SIM_Batch_{date_str}.csv")

    bootstrap_expiry = datetime(datetime.now().year + 5, 12, 31).strftime("%m/%d/%Y")
    vehicle_dispatch_date = datetime.today().strftime("%m/%d/%Y")

    with open(output_file, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "uin", "vinNo", "iccid", "imei",
            "cardStatus", "deviceModel",
            "bootstrapExpiryDate", "dealerState",
            "vehicleModel", "vehicleDispatchDate"
        ])

        for i in range(num_records):
            record = dataset[i % len(dataset)]
            writer.writerow([
                record["uin"],
                record["vin"],
                record["iccid"],
                record["imei"],
                CARD_STATUS,
                DEVICE_MODEL,
                bootstrap_expiry,
                DEALER_STATE_DEFAULT,
                VEHICLE_MODEL,
                vehicle_dispatch_date
            ])

    print(f"✅ SIM batch with {num_records} records written to: {output_file}")
    return output_file