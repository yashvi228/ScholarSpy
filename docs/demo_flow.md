# Demo Flow

## User Journey

### 1. Registration & Login
1. User visits the homepage
2. Clicks "Sign Up" to create an account
3. Fills in email, password, and full name
4. Account is created and user is logged in automatically
5. User is redirected to dashboard

### 2. Profile Setup
1. User navigates to Profile page
2. Fills in:
   - Category (SC, ST, OBC, etc.)
   - Income Range
   - State
3. Profile is saved

### 3. Search Scholarships
1. User goes to homepage
2. Uses search bar to find scholarships
3. Applies filters (category, state, amount range)
4. Views scholarship cards with eligibility scores
5. Clicks on a scholarship to see details

### 4. Personalized Recommendations
1. User goes to Dashboard
2. Sees personalized recommendations based on profile
3. Scholarships are sorted by eligibility score
4. User can click to view details or apply

### 5. Application
1. User views scholarship details
2. Clicks "Apply Now" button
3. Redirected to external application page

## Admin/System Flow

### 1. Scraping
1. Scheduler runs daily at 2 AM
2. Scrapers fetch data from:
   - Government portals
   - Private scholarship websites
3. Data is cleaned and normalized
4. Scholarships are indexed in ElasticSearch

### 2. Matching
1. When user searches, eligibility matcher calculates scores
2. Scores based on:
   - Category match (40%)
   - State match (30%)
   - Income eligibility (20%)
   - Other criteria (10%)
3. Results are sorted by score

### 3. Notifications
1. System checks for approaching deadlines
2. Sends email alerts to interested users
3. Alerts sent 7 days and 1 day before deadline

