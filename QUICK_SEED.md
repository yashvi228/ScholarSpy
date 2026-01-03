# Quick Start: Seed Dummy Data

## One-Command Setup

### Seed 50 Scholarships
```bash
cd backend
source venv/bin/activate
python scripts/seed_data.py
```

This will:
- ✅ Create 50 scholarships across all categories
- ✅ Distribute across different states
- ✅ Set varied amounts (₹5,000 - ₹80,000)
- ✅ Set deadlines 30-180 days from now
- ✅ Index into ElasticSearch

## Verify It Worked

```bash
# Check scholarship count
curl "http://localhost:8000/api/v1/scholarships/?page_size=100" | python -m json.tool | grep -c "title"

# Search by category
curl "http://localhost:8000/api/v1/scholarships/?category=SC"

# Search by state
curl "http://localhost:8000/api/v1/scholarships/?state=Maharashtra"
```

## Dummy Users

You can register these users via the frontend or API:

**All passwords: `password123`**

1. rahul.sharma@example.com - General, Maharashtra
2. priya.patel@example.com - OBC, Gujarat  
3. amit.kumar@example.com - SC, Bihar
4. kavita.singh@example.com - ST, Jharkhand
5. rohan.verma@example.com - EWS, Uttar Pradesh

See `SEED_DATA.md` for full list.

## Test in Frontend

1. Open http://localhost:5173
2. Search for scholarships
3. Filter by category/state
4. Register/login with dummy users
5. View personalized recommendations

Done! 🎉

