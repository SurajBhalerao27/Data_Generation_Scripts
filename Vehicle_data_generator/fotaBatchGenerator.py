# ---------------------------------------------------------
# fotaBatchGenerator.py — Enhanced FOTA Batch Generator Module
# ---------------------------------------------------------
import csv
import os
import random
import data  # Uses your existing data.py


def generate_fota_batch_csv(output_file, number_of_records, ufw_version=None, model=None):
    """
    Generates a FOTA CSV file using dataset values from data.py.
    Writes columns: UIN, UFW_VERSION, MODEL, STATE, RTO_CODE, IMEI.

    Parameters:
        output_file (str): Name of the output CSV file.
        number_of_records (int): Number of records to generate.
        ufw_version (str): Firmware version (from main input).
        model (str): Device model (from main input).
    """

    # --- Load dataset from data.py ---
    if not hasattr(data, "get_all_data"):
        raise AttributeError("data module must define get_all_data().")

    dataset = data.get_all_data()
    if number_of_records > len(dataset):
        raise ValueError(
            f"Requested {number_of_records} records, but only {len(dataset)} are available."
        )

    # --- Create output directory if missing ---
    os.makedirs("output", exist_ok=True)
    output_path = os.path.join("output", output_file)

    # --- Prepare list of states ---
    all_states = list(data.RTO_CODES.keys())

    # --- Write CSV file ---
    with open(output_path, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["UIN", "UFW_VERSION", "MODEL", "STATE", "RTO_CODE", "IMEI"])

        for i in range(number_of_records):
            record = dataset[i]
            state = random.choice(all_states)
            rto_code = random.choice(data.RTO_CODES[state])

            writer.writerow([
                record["uin"],
                ufw_version or "FW_DEFAULT",
                model or "MODEL_DEFAULT",
                state,
                rto_code,
                record["imei"]
            ])

    print(f"✅ {number_of_records} FOTA records written successfully to '{output_path}'")
    return output_path
