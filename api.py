import requests
import json
import concurrent.futures

LOGIN_API_URL  = "http://20.219.88.214:6109/api/crm/generateToken"
VIN_API_URL = "http://20.219.88.214:6109/api/crm/generateTickets"

login_payload  = {
    "username": "accoladeCrm",
    "password": "admin@123"
}

# Base payload
base_payload = {
    "ICCID": "89916430934728770133",
    "UIN_NO": "ACON4NA082300008699",
    "DEVICE_IMEI": "861564061408699",
    "DEVICE_MAKE": "ACCOLADE",
    "DEVICE_MODEL": "AEPL051401",
    "ENGINE_NO": "ENGINE_SR_N_30032103",
    "REG_NUMBER": "MH14FF9204",
    "VEHICLE_OWNER_LAST_NAME": "Bhalerao",
    "ADDRESS_LINE_1": "3rd floor,Shantiban Society",
    "ADDRESS_LINE_2": "Behind Walnut School",
    "VEHICLE_OWNER_CITY": "Shivane",
    "VEHICLE_OWNER_DISTRICT": "Pune",
    "VEHICLE_OWNER_STATE": "Maharashtra",
    "VEHICLE_OWNER_COUNTRY": "India",
    "VEHICLE_OWNER_PINCODE": "411045",
    "VEHICLE_OWNER_REGISTERED_MOBILE": "7883841781",
    "POS_CODE": "AB123",
    "POA_DOC_NAME": "PANAB123",
    "POA_DOC_NO": "PAN1AB123",
    "POI_DOC_TYPE": "ADHARAB123",
    "POI_DOC_NO": "ADHARXYZ123",
    "RTO_OFFICE_CODE": "MH14",
    "RTO_STATE": "DL",
    "PRIMARY_OPERATOR": "AIRTEL",
    "SECONDARY_OPERATOR": "BSNL",
    "PRIMARY_MOBILE_NUMBER": "8765284847",
    "SECONDARY_MOBILE_NUMBER": "7992635726",
    "VEHICLE_MODEL": "SAFARI",
    "DEALER_CODE": "1133",
    "COMMERCIAL_ACTIVATION_START_DATE": "2025-05-01",
    "COMMERCIAL_ACTIVATION_EXPIRY_DATE": "2028-05-01",
    "MFG_YEAR": "2025",
    "INVOICE_DATE": "2025-05-01",
    "INVOICE_NUMBER": "AEPL18012024-01",
    "CERTIFICATE_VALIDITY_DURATION_IN_YEAR": 2
}


# Step 1: Login once
login_headers = {"Content-Type": "application/json"}
resp_login = requests.post(LOGIN_API_URL, headers=login_headers, json=login_payload)

if resp_login.status_code != 200:
    print(f"Login failed: {resp_login.status_code} | {resp_login.text}")
    exit()

# Extract token from login response
token_data = resp_login.json()
auth_token = token_data.get("authToken") or token_data.get("token")
if not auth_token:
    print(f"No token in login response: {token_data}")
    exit()

print(f"Login successful! Token: {auth_token}")

# Step 2: Use token for all VIN requests
vin_headers = {
    "token": auth_token,
    "Content-Type": "application/json"
}

for i in range(40, 46):  # Example: VIN 1 to 25
    payload = base_payload.copy()
    payload["VIN_NO"] = f"SURAJ07082025_{i}"
    resp_vin = requests.post(VIN_API_URL, headers=vin_headers, json=[payload])
    print(f"[VIN {i}] VIN_NO: {payload['VIN_NO']} => Status: {resp_vin.status_code} | {resp_vin.text}")