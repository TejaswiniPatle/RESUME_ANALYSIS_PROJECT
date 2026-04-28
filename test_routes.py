"""Test if routes are registered correctly"""
from app_advanced import app

with app.app_context():
    print("\n=== Registered Routes ===")
    for rule in app.url_map.iter_rules():
        if rule.endpoint != 'static':
            print(f"{rule.rule:50s} -> {rule.endpoint}")
    print("=" * 80)
