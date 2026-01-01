# ScholarLens

A comprehensive scholarship search and matching platform that helps students find scholarships tailored to their profile.

## Features

- 🔍 **Advanced Search**: Search scholarships by title, description, provider, category, state, and amount
- 🎯 **Personalized Recommendations**: Get scholarship recommendations based on your profile (category, income, state)
- 📊 **Eligibility Scoring**: Automatic eligibility score calculation for each scholarship
- 🔔 **Deadline Alerts**: Email notifications for approaching deadlines
- 🕷️ **Automated Scraping**: Daily scraping from government and private scholarship portals
- 🔐 **User Authentication**: Secure JWT-based authentication
- 📱 **Responsive Design**: Modern, mobile-friendly UI

## Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **ElasticSearch**: Search and indexing engine
- **JWT**: Authentication
- **BeautifulSoup4**: Web scraping
- **APScheduler**: Background job scheduling

### Frontend
- **React**: UI library
- **React Router**: Routing
- **Axios**: HTTP client
- **Vite**: Build tool

## Project Structure

```
ScholarLens/
├── backend/          # FastAPI backend
├── frontend/         # React frontend
├── docs/            # Documentation
└── docker-compose.yml
```

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Python 3.11+ (for local development)
- Node.js 18+ (for local development)

### Using Docker Compose

1. Clone the repository:
```bash
git clone <repository-url>
cd hackathon
```

2. Copy environment files:
```bash
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
```

3. Start all services:
```bash
docker-compose up -d
```

4. Access the application:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Local Development

#### Backend

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Start ElasticSearch (using Docker):
```bash
docker run -d -p 9200:9200 -e "discovery.type=single-node" elasticsearch:8.11.0
```

6. Run the server:
```bash
uvicorn app.main:app --reload
```

#### Frontend

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your API URL
```

4. Start development server:
```bash
npm run dev
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login user
- `POST /api/v1/auth/refresh` - Refresh token

### Users
- `GET /api/v1/users/me` - Get current user profile
- `PUT /api/v1/users/me` - Update user profile
- `DELETE /api/v1/users/me` - Delete user account

### Scholarships
- `GET /api/v1/scholarships/` - Search scholarships
- `GET /api/v1/scholarships/{id}` - Get scholarship details
- `GET /api/v1/scholarships/recommended/list` - Get recommended scholarships

## Configuration

### Backend Environment Variables

- `ELASTICSEARCH_URL`: ElasticSearch connection URL
- `SECRET_KEY`: JWT secret key
- `SMTP_USER`: Email service username
- `SMTP_PASSWORD`: Email service password

### Frontend Environment Variables

- `VITE_API_BASE_URL`: Backend API base URL

## Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License

## Hackathon Categories

This project fits into the **INFO HUNTER (Data Aggregation)** category:
- Scholarship scrapers from multiple sources
- Data aggregation and normalization
- Intelligent search and matching
- ElasticSearch for fast retrieval

