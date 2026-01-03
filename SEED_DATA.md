# Seed Dummy Data Guide

## Overview
This guide helps you populate the database with dummy users and 50 scholarships for testing.

## Prerequisites
- Backend server running
- ElasticSearch running (for scholarships)
- Database setup (for users, if using SQL database)

## Step 1: Seed Scholarships (50 scholarships)

Scholarships are stored in ElasticSearch. Run:

```bash
cd backend
source venv/bin/activate
python scripts/seed_data.py
```

This will:
- ✅ Generate 50 scholarships with varied data
- ✅ Distribute across all categories (SC, ST, OBC, General, EWS, Minority)
- ✅ Include different states, amounts, and deadlines
- ✅ Index them into ElasticSearch

### Scholarship Distribution
- **Categories**: SC, ST, OBC, General, EWS, Minority (distributed randomly)
- **States**: All 28 Indian states (randomly assigned)
- **Amounts**: ₹5,000 to ₹80,000 (varied)
- **Deadlines**: 30 to 180 days from now

## Step 2: Seed Users (10 dummy users)

### Option A: If using SQL Database
```bash
cd backend
source venv/bin/activate
python scripts/seed_users.py
```

### Option B: Manual Registration via API
Use the registration endpoint to create users:

```bash
# Example: Create a user
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "rahul.sharma@example.com",
    "password": "password123",
    "full_name": "Rahul Sharma"
  }'
```

### Dummy Users List
All users have password: `password123`

1. **Rahul Sharma** - rahul.sharma@example.com (General, Maharashtra)
2. **Priya Patel** - priya.patel@example.com (OBC, Gujarat)
3. **Amit Kumar** - amit.kumar@example.com (SC, Bihar)
4. **Kavita Singh** - kavita.singh@example.com (ST, Jharkhand)
5. **Rohan Verma** - rohan.verma@example.com (EWS, Uttar Pradesh)
6. **Sneha Reddy** - sneha.reddy@example.com (General, Telangana)
7. **Vikram Malhotra** - vikram.malhotra@example.com (OBC, Punjab)
8. **Ananya Iyer** - ananya.iyer@example.com (General, Tamil Nadu)
9. **Arjun Nair** - arjun.nair@example.com (Minority, Kerala)
10. **Meera Desai** - meera.desai@example.com (General, Karnataka)

## Step 3: Verify Data

### Check Scholarships
```bash
# Search all scholarships
curl http://localhost:8000/api/v1/scholarships/

# Search by category
curl "http://localhost:8000/api/v1/scholarships/?category=SC"

# Search by state
curl "http://localhost:8000/api/v1/scholarships/?state=Maharashtra"
```

### Check Users
```bash
# Login as a user
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=rahul.sharma@example.com&password=password123"
```

## Test the Application

1. **Frontend**: http://localhost:5173
   - Search for scholarships
   - Filter by category, state, amount
   - Register/login with dummy users

2. **API Docs**: http://localhost:8000/docs
   - Test all endpoints
   - View scholarship data

## Scholarship Categories Distribution

The 50 scholarships are distributed as:
- **SC**: ~8-9 scholarships
- **ST**: ~8-9 scholarships
- **OBC**: ~8-9 scholarships
- **General**: ~8-9 scholarships
- **EWS**: ~8-9 scholarships
- **Minority**: ~8-9 scholarships

## Troubleshooting

### ElasticSearch Connection Error
```bash
# Check if ElasticSearch is running
curl http://localhost:9201/_cluster/health

# Start ElasticSearch if not running
./start_elasticsearch.sh
```

### Database Connection Error
- Check if database is configured
- Verify database connection settings in `.env`
- Check if database tables exist

### No Scholarships Showing
- Verify ElasticSearch index exists
- Check backend logs for errors
- Run seed script again

## Next Steps

After seeding:
1. ✅ Test search functionality
2. ✅ Test filtering by category/state
3. ✅ Test user registration/login
4. ✅ Test personalized recommendations
5. ✅ Test eligibility scoring

Enjoy testing ScholarLens! 🎓

