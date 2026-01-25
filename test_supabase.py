import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import test_connection, init_db

print("=" * 60)
print("SUPABASE CONNECTION TEST")
print("=" * 60)

# Test connection
print("\n1. Testing connection...")
if test_connection():
    print("✓ Connection successful!")
else:
    print("✗ Connection failed!")
    sys.exit(1)

# Create tables
print("\n2. Creating tables...")
if init_db():
    print("✓ Tables created successfully!")
else:
    print("✗ Failed to create tables!")
    sys.exit(1)

print("\n" + "=" * 60)
print("SETUP COMPLETE! ✓")
print("=" * 60)