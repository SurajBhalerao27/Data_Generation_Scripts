from instititionalSalesGenerator import generate_institutional_sales
from simBatchGenerator import generate_sim_batch_csv
from ticketJsonGenerator import generate_json_data
from fotaBatchGenerator import generate_fota_batch_csv


def main():
    print("\n🚗 --- Vehicle Data Generator ---")
    print("1. Generate SIM Batch Details")
    print("2. Generate Ticketing Tool JSON Data")
    print("3. Generate FOTA Batch CSV File")
    print("4. Generate Institutional Sales Data")
    print("----------------------------------------------------")

    choice = input("Enter your choice : ").strip()

    # -------------------------------------------------------------------------
    # Option 1: Generate SIM Batch Details
    # Description:
    #   Creates a CSV file containing SIM batch data.
    #   Useful for generating production or testing datasets.
    # -------------------------------------------------------------------------
    if choice == '1':
        number_of_records = get_int_input("Enter number of records (default: 5): ", 5)
        generate_sim_batch_csv(number_of_records)

    # -------------------------------------------------------------------------
    # Option 2: Generate Ticketing Tool JSON Data
    # Description:
    #   Produces JSON data for the ticketing system.
    #   Helpful for simulating ticket creation or updates.
    # -------------------------------------------------------------------------
    elif choice == '2':
        number_of_records = get_int_input("Enter number of records (default: 2): ", 2)
        generate_json_data(number_of_records)

    # -------------------------------------------------------------------------
    # Option 3: Generate FOTA Batch CSV File
    # Description:
    #   Creates CSV data for Firmware Over-The-Air batch operations.
    # -------------------------------------------------------------------------
    elif choice == '3':
        output_file = input("Enter output file name (default: fota_batch.csv): ").strip() or "fota_batch.csv"
        record_count = get_int_input("Enter number of records (default: 5): ", 5)
        ufw_version = input("Enter Firmware version: ").strip() or "FW_1.0"
        model = input("Enter Device model: ").strip() or "ModelX"
        generate_fota_batch_csv(output_file, record_count, ufw_version, model)

    # -------------------------------------------------------------------------
    # Option 4: Generate Institutional Sales Data
    # Description:
    #   Generates structured institutional sales data.
    #   Can be saved in the specified directory or in the current one.
    # -------------------------------------------------------------------------
    elif choice == '4':
        number_of_records = get_int_input("Enter number of records (default: 5): ", 5)
        output_dir = input("Enter output directory (leave blank for current): ").strip() or None
        generate_institutional_sales(number_of_records, output_dir)

    else:
        print("\n❌ Invalid choice. Please select a valid option.")

def get_int_input(prompt, default):
    """
    Helper function for safe integer input with a default fallback.
    Ensures that invalid entries do not crash the program.
    """
    try:
        value = input(prompt).strip()
        return int(value) if value else default
    except ValueError:
        print(f"⚠️ Invalid input. Using default value: {default}")
        return default


if __name__ == "__main__":
    try:
        main()
        print("\n✅ Task completed successfully.")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")