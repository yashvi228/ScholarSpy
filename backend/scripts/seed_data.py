#!/usr/bin/env python3
"""
Script to seed dummy data: users and 50 scholarships
Run with: python scripts/seed_data.py
"""

import asyncio
import sys
from pathlib import Path
from datetime import datetime, timedelta
import random

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.database.elastic_client import ElasticClient
from app.models.scholarship import Scholarship
from app.utils.constants import CATEGORIES, INDIAN_STATES, AMOUNT_TYPES

# Dummy user data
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

# Scholarship templates
SCHOLARSHIP_TEMPLATES = [
    {
        "title": "Post Matric Scholarship for {category} Students",
        "provider": "Ministry of Social Justice and Empowerment",
        "amount_range": (25000, 50000),
        "eligibility": "Students belonging to {category} category with family income below 2.5 Lakhs per annum",
    },
    {
        "title": "{state} State Merit Scholarship",
        "provider": "{state} State Government",
        "amount_range": (10000, 30000),
        "eligibility": "Merit-based scholarship for students from {state} with minimum 75% marks",
    },
    {
        "title": "National Scholarship for {category} Students",
        "provider": "Government of India",
        "amount_range": (20000, 40000),
        "eligibility": "Open to {category} category students pursuing higher education",
    },
    {
        "title": "Dr. Ambedkar Post Matric Scholarship",
        "provider": "Ministry of Social Justice",
        "amount_range": (15000, 35000),
        "eligibility": "For {category} category students with annual family income below 2 Lakhs",
    },
    {
        "title": "{state} State Educational Scholarship",
        "provider": "{state} Education Department",
        "amount_range": (5000, 25000),
        "eligibility": "State residents belonging to {category} category",
    },
    {
        "title": "Central Sector Scholarship for {category}",
        "provider": "Ministry of Education",
        "amount_range": (30000, 60000),
        "eligibility": "Merit-cum-means scholarship for {category} students",
    },
    {
        "title": "Minority Scholarship Program",
        "provider": "Ministry of Minority Affairs",
        "amount_range": (20000, 50000),
        "eligibility": "For minority community students with family income below 2 Lakhs",
    },
    {
        "title": "{state} Chief Minister Scholarship",
        "provider": "{state} Chief Minister's Office",
        "amount_range": (25000, 50000),
        "eligibility": "Meritorious students from {state} belonging to {category} category",
    },
    {
        "title": "Top Class Education Scheme for {category}",
        "provider": "Ministry of Social Justice",
        "amount_range": (40000, 80000),
        "eligibility": "For {category} students pursuing professional courses",
    },
    {
        "title": "{state} State Talent Scholarship",
        "provider": "{state} Higher Education Department",
        "amount_range": (15000, 30000),
        "eligibility": "Talent-based scholarship for {category} students from {state}",
    },
]


def generate_scholarships(count=50):
    """Generate 50 scholarships with varied data"""
    scholarships = []
    
    for i in range(count):
        # Random category
        category = random.choice(CATEGORIES)
        
        # Random state
        state = random.choice(INDIAN_STATES)
        
        # Random template
        template = random.choice(SCHOLARSHIP_TEMPLATES)
        
        # Generate title
        title = template["title"].format(category=category, state=state)
        
        # Generate description
        description = f"{title} is a prestigious scholarship program designed to support students in their educational journey. This scholarship aims to provide financial assistance to deserving candidates."
        
        # Generate amount
        amount_min, amount_max = template["amount_range"]
        amount = random.randint(amount_min, amount_max)
        
        # Generate eligibility
        eligibility = template["eligibility"].format(category=category, state=state)
        
        # Random amount type
        amount_type = random.choice(AMOUNT_TYPES)
        
        # Random deadline (30 to 180 days from now)
        days_ahead = random.randint(30, 180)
        deadline = datetime.utcnow() + timedelta(days=days_ahead)
        
        # Generate tags
        tags = [category, state, "Government", "Merit-based"]
        if random.random() > 0.5:
            tags.append("Need-based")
        if random.random() > 0.5:
            tags.append("Professional Course")
        
        # Generate URLs
        source_url = f"https://scholarships.gov.in/scholarship-{i+1}"
        application_link = f"https://scholarships.gov.in/apply/{i+1}"
        
        # Create Scholarship model for indexing
        scholarship = Scholarship(
            title=title,
            description=description,
            provider=template["provider"].format(state=state),
            amount=float(amount),
            amount_type=amount_type,
            category=category,
            state=state,
            eligibility_criteria=eligibility,
            application_deadline=deadline,
            application_link=application_link,
            source_url=source_url,
            tags=tags,
            is_active=True,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        
        scholarships.append(scholarship)
    
    return scholarships


async def seed_scholarships():
    """Seed scholarships into ElasticSearch"""
    import aiohttp
    
    print("🔍 Connecting to ElasticSearch...")
    
    # Check if ElasticSearch is running
    from app.config import settings
    es_url = settings.ELASTICSEARCH_URL
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{es_url}/_cluster/health", timeout=aiohttp.ClientTimeout(total=5)) as resp:
                if resp.status == 200:
                    health = await resp.json()
                    print(f"✅ ElasticSearch is running (status: {health.get('status', 'unknown')})")
                else:
                    print(f"⚠️  ElasticSearch responded with status {resp.status}")
    except aiohttp.ClientError as e:
        print(f"❌ Cannot connect to ElasticSearch at {es_url}")
        print(f"   Error: {str(e)}")
        print("\n💡 Make sure ElasticSearch is running:")
        print("   ./start_elasticsearch.sh")
        print("   OR")
        print("   docker run -d --name elasticsearch -p 9201:9200 \\")
        print("     -e 'discovery.type=single-node' \\")
        print("     -e 'xpack.security.enabled=false' \\")
        print("     docker.elastic.co/elasticsearch/elasticsearch:8.11.0")
        return
    
    client = ElasticClient()
    try:
        await client.connect()
        print("✅ Connected to ElasticSearch")
    except Exception as e:
        print(f"❌ Failed to connect to ElasticSearch: {str(e)}")
        return
    
    print("📚 Generating 50 scholarships...")
    scholarships = generate_scholarships(50)
    
    print(f"💾 Indexing {len(scholarships)} scholarships...")
    success_count = 0
    error_count = 0
    
    for i, scholarship in enumerate(scholarships, 1):
        try:
            await client.index_scholarship(scholarship)
            success_count += 1
            if i % 10 == 0:
                print(f"   Indexed {i}/{len(scholarships)} scholarships...")
        except Exception as e:
            error_count += 1
            print(f"   Error indexing scholarship {i}: {str(e)}")
    
    print(f"\n✅ Successfully indexed {success_count} scholarships")
    if error_count > 0:
        print(f"⚠️  Failed to index {error_count} scholarships")
    
    try:
        await client.disconnect()
    except:
        pass
    print("✅ Done!")


def print_user_data():
    """Print dummy user data for manual insertion"""
    print("\n" + "="*60)
    print("DUMMY USER DATA (for database insertion)")
    print("="*60)
    print("\nYou can use these users for testing:\n")
    print("📝 Default password for all users: password123")
    print("\nRegister these users via API or frontend:\n")
    
    for user in DUMMY_USERS:
        print(f"Email: {user['email']}")
        print(f"Full Name: {user['full_name']}")
        print(f"Password: password123")
        print(f"Category: {user['category']}")
        print(f"State: {user['state']}")
        print(f"Income Range: {user['income_range']}")
        print("-" * 60)
    
    print("\n💡 To create users, use the registration endpoint:")
    print("   POST http://localhost:8000/api/v1/auth/register")
    print("   OR register via frontend at http://localhost:5173/register")


async def main():
    """Main function"""
    print("🌱 Seeding ScholarLens Database")
    print("="*60)
    
    # Seed scholarships
    await seed_scholarships()
    
    # Print user data
    print_user_data()
    
    print("\n" + "="*60)
    print("✅ Data seeding complete!")
    print("="*60)
    print("\n📝 Note: Dummy users need to be inserted into your database manually")
    print("   or through your user registration endpoint.")
    print("\n🔗 Test the data:")
    print("   - Search scholarships: http://localhost:8000/api/v1/scholarships/")
    print("   - View API docs: http://localhost:8000/docs")


if __name__ == "__main__":
    asyncio.run(main())

