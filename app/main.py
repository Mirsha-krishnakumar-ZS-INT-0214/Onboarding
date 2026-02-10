from app.config import setup_logging
from app.service import process_user

def main():
    setup_logging()

    user_data = {
        "id": 1,
        "name": "Mirsha Morningstar",
        "email": "mirsha.krishnakumar@zucisystems.com"
    }

    user = process_user(user_data)
    print(user)

if __name__ == "__main__":
    main()
