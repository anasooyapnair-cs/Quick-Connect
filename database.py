import datetime
from werkzeug.security import generate_password_hash, check_password_hash
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# ---------------- Google Sheets Setup ---------------- #
scope = ["https://spreadsheets.google.com/feeds",'https://www.googleapis.com/auth/drive']
creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)

# ---------------- CHANGE SPREADSHEET NAME HERE ---------------- #
users_sheet = client.open("QuickConnectDB").worksheet("users")
jobs_sheet = client.open("QuickConnectDB").worksheet("jobs")

# ---------------- USER HELPERS ---------------- #
def get_next_user_id():
    records = users_sheet.get_all_records()
    return len(records) + 1

def find_user_by_phone(phone):
    records = users_sheet.get_all_records()
    for user in records:
        if str(user["phone"]) == str(phone):
            return user
    return None

def create_user(name, phone, password, role):
    user_id = get_next_user_id()
    hashed_password = generate_password_hash(password)
    verified = 1 if role == "client" else 0  # workers need manual verification

    users_sheet.append_row([
        user_id,          # id
        name,             # name
        phone,            # phone
        hashed_password,  # password
        0,                # rating
        0,                # jobs_done
        "",               # job
        verified,         # verified
        str(datetime.datetime.now())  # created_at
    ])
    return user_id

def verify_password(stored_hash, password):
    return check_password_hash(stored_hash, password)