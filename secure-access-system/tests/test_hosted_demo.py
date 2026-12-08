from models import User, VisitorPass
from scripts.reset_demo import reset_demo
from scripts.seed_demo import DOMAIN


def test_home_address_opens_sign_in(client):
    assert client.get("/").location.endswith("/login")


def test_reset_replaces_changes_with_fresh_demo_data(app, make_user):
    reset_demo("Demo@2026")
    make_user(email="someone@example.com")
    VisitorPass.query.delete()
    summary = reset_demo("Demo@2026")
    assert summary["created_users"] == 16 and not User.query.filter_by(email="someone@example.com").first()
    assert VisitorPass.query.count() and User.query.filter(User.email.like(f"%@{DOMAIN}")).count() == 16
