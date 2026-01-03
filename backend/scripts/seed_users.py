#!/usr/bin/env python3
"""
Script to seed dummy users into the database
Run with: python scripts/seed_users.py
"""

import sys
from pathlib import Path
from datetime import datetime

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.core.security import hash_password

# Try to import database setup
try:
    from app.database.db import get_db
    from app.models.user import User
    from sqlalchemy.orm import Session
    
    DUMMY_USERS = [
        {"email": "rahul.sharma@example.com", "full_name": "Rahul Sharma", "category": "General", "state": "Maharashtra", "income_range": "1 Lakh - 3 Lakhs"},
        {"email": "priya.patel@example.com", "full_name": "Priya Patel", "category": "OBC", "state": "Gujarat", "income_range": "Below 1 Lakh"},
        {"email": "amit.kumar@example.com", "full_name": "Amit Kumar", "category": "SC", "state": "Bihar", "income_range": "Below 1 Lakh"},
        {"email": "kavita.singh@example.com", "full_name": "Kavita Singh", "category": "ST", "state": "Jharkhand", "income_range": "1 Lakh - 3 Lakhs"},
        {"email": "rohan.verma@example.com", "full_name": "Rohan Verma", "category": "EWS", "state": "Uttar Pradesh", "income_range": "1 Lakh - 3 Lakhs"},
        {"email": "sneha.reddy@example.com", "full_name": "Sneha Reddy", "category": "General", "state": "Telangana", "income_range": "3 Lakhs - 5 Lakhs"},
        {"email": "vikram.malhotra@example.com", "full_name": "Vikram Malhotra", "category": "OBC", "state": "Punjab", "income_range": "Above 5 Lakhs"},
        {"email": "ananya.iyer@example.com", "full_name": "Ananya Iyer", "category": "General", "state": "Tamil Nadu", "income_range": "1 Lakh - 3 Lakhs"},
        {"email": "arjun.nair@example.com", "full_name": "Arjun Nair", "category": "Minority", "state": "Kerala", "income_range": "Below 1 Lakh"},
        {"email": "meera.desai@example.com", "full_name": "Meera Desai", "category": "General", "state": "Karnataka", "income_range": "3 Lakhs - 5 Lakhs"},
    ]
    
    def seed_users():
        """Seed users into database"""
        print("👥 Seeding dummy users...")
        db: Session = next(get_db())
        
        created_count = 0
        skipped_count = 0
        
        for user_data in DUMMY_USERS:
            # Check if user already exists
            existing = db.query(User).filter(User.email == user_data["email"]).first()
            if existing:
                print(f"   ⏭️  User {user_data['email']} already exists, skipping...")
                skipped_count += 1
                continue
            
            # Create new user
            new_user = User(
                email=user_data["email"],
                full_name=user_data["full_name"],
                category=user_data["category"],
                state=user_data["state"],
                income_range=user_data["income_range"],
                password_hash=hash_password("password123"),  # Default password
                is_active=True,
                created_at=datetime.utcnow()
            )
            
            db.add(new_user)
            created_count += 1
            print(f"   ✅ Created user: {user_data['email']}")
        
        db.commit()
        print(f"\n✅ Created {created_count} users")
        if skipped_count > 0:
            print(f"⏭️  Skipped {skipped_count} existing users")
        print("\n📝 Default password for all users: password123")
    
    if __name__ == "__main__":
        seed_users()
        
except ImportError as e:
    print("⚠️  Database setup not found. Users need to be created manually.")
    print(f"   Error: {str(e)}")
    print("\n📝 You can create users through the registration endpoint:")
    print("   POST http://localhost:8000/api/v1/auth/register")
    print("\n   Or use the following dummy user data:")
    print("\n" + "="*60)
    for user in [
        {"email": "rahul.sharma@example.com", "full_name": "Rahul Sharma", "category": "General", "state": "Maharashtra"},
        {"email": "priya.patel@example.com", "full_name": "Priya Patel", "category": "OBC", "state": "Gujarat"},
        {"email": "amit.kumar@example.com", "full_name": "Amit Kumar", "category": "SC", "state": "Bihar"},
    ]:
        print(f"Email: {user['email']}")
        print(f"Name: {user['full_name']}")
        print(f"Category: {user['category']}, State: {user['state']}")
        print(f"Password: password123")
        print("-" * 60)

