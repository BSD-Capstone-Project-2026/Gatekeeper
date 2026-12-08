import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models import db
from scripts.seed_demo import seed_demo


def reset_demo(password):
    db.drop_all()
    db.create_all()
    return seed_demo(password)


if __name__ == "__main__":
    if "--yes" not in sys.argv:
        sys.exit("This deletes all data and reloads the demo data. Run again with --yes.")
    from dotenv import load_dotenv
    load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env"))
    from app import create_app
    with create_app().app_context():
        summary = reset_demo(os.environ.get("DEMO_SEED_PASSWORD", "Demo@2026"))
    print(f"Demo data reset ({summary['created_users']} accounts).")
