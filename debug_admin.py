"""
Debug script to check why admin routes are not working
"""
import sys

print("=" * 60)
print("DEBUGGING ADMIN ROUTES")
print("=" * 60)

# Step 1: Import app
print("\n1. Importing app...")
try:
    from app_advanced import app
    print("   ✅ App imported successfully")
except Exception as e:
    print(f"   ❌ Error importing app: {e}")
    sys.exit(1)

# Step 2: Check admin blueprint
print("\n2. Checking admin blueprint...")
try:
    from routes.admin import bp as admin_bp
    print(f"   ✅ Admin blueprint imported")
    print(f"   Blueprint name: {admin_bp.name}")
    print(f"   URL prefix: {admin_bp.url_prefix}")
except Exception as e:
    print(f"   ❌ Error importing admin blueprint: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Step 3: List all registered routes
print("\n3. Checking registered routes...")
admin_routes = []
all_routes = []

for rule in app.url_map.iter_rules():
    all_routes.append(str(rule))
    if 'admin' in rule.endpoint or '/admin' in rule.rule:
        admin_routes.append((rule.rule, rule.endpoint))

print(f"   Total routes registered: {len(all_routes)}")
print(f"   Admin routes found: {len(admin_routes)}")

if admin_routes:
    print("\n   Admin routes:")
    for rule, endpoint in admin_routes:
        print(f"   - {rule} -> {endpoint}")
else:
    print("\n   ❌ NO ADMIN ROUTES FOUND!")
    print(f"\n   First 10 registered routes:")
    for route in all_routes[:10]:
        print(f"   - {route}")

# Step 4: Check if blueprints are registered
print("\n4. Checking registered blueprints...")
if hasattr(app, 'blueprints'):
    print(f"   Registered blueprints: {list(app.blueprints.keys())}")
    if 'admin' in app.blueprints:
        print("   ✅ Admin blueprint IS registered")
    else:
        print("   ❌ Admin blueprint NOT registered")
else:
    print("   ❌ App has no blueprints attribute")

# Step 5: Try to manually register
print("\n5. Attempting manual blueprint registration...")
try:
    if 'admin' not in app.blueprints:
        from routes.admin import bp as admin_bp
        app.register_blueprint(admin_bp)
        print("   ✅ Admin blueprint registered manually")
        
        # Check routes again
        admin_routes_after = []
        for rule in app.url_map.iter_rules():
            if 'admin' in rule.endpoint or '/admin' in rule.rule:
                admin_routes_after.append((rule.rule, rule.endpoint))
        
        print(f"   Admin routes after registration: {len(admin_routes_after)}")
        if admin_routes_after:
            for rule, endpoint in admin_routes_after:
                print(f"   - {rule} -> {endpoint}")
    else:
        print("   ℹ️  Admin blueprint already registered")
except Exception as e:
    print(f"   ❌ Error during manual registration: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("DEBUG COMPLETE")
print("=" * 60)
