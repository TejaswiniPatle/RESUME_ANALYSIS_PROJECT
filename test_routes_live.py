"""Test if routes are accessible in the running app"""
from app_advanced import app

with app.app_context():
    rules = list(app.url_map.iter_rules())
    print(f"Total routes: {len(rules)}\n")
    
    admin_routes = [r for r in rules if '/admin' in r.rule]
    print(f"Admin routes count: {len(admin_routes)}\n")
    
    print("All admin routes:")
    for rule in admin_routes:
        print(f"  {rule.rule} -> {rule.endpoint}")
    
    print("\n" + "="*50)
    print("Registered blueprints:")
    for bp_name in app.blueprints:
        print(f"  - {bp_name}")
