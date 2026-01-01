# API Contract

## Authentication Endpoints

### Register
- **POST** `/api/v1/auth/register`
- **Request Body:**
  ```json
  {
    "email": "user@example.com",
    "password": "password123",
    "full_name": "John Doe"
  }
  ```
- **Response:**
  ```json
  {
    "access_token": "eyJ...",
    "token_type": "bearer"
  }
  ```

### Login
- **POST** `/api/v1/auth/login`
- **Request Body:** (Form Data)
  - `username`: email
  - `password`: password
- **Response:**
  ```json
  {
    "access_token": "eyJ...",
    "token_type": "bearer"
  }
  ```

## User Endpoints

### Get Current User
- **GET** `/api/v1/users/me`
- **Headers:** `Authorization: Bearer <token>`
- **Response:**
  ```json
  {
    "id": "user_id",
    "email": "user@example.com",
    "full_name": "John Doe",
    "category": "SC",
    "income_range": "1 Lakh - 3 Lakhs",
    "state": "Karnataka",
    "created_at": "2024-01-01T00:00:00"
  }
  ```

### Update User
- **PUT** `/api/v1/users/me`
- **Headers:** `Authorization: Bearer <token>`
- **Request Body:**
  ```json
  {
    "full_name": "John Doe",
    "category": "SC",
    "income_range": "1 Lakh - 3 Lakhs",
    "state": "Karnataka"
  }
  ```

## Scholarship Endpoints

### Search Scholarships
- **GET** `/api/v1/scholarships/`
- **Query Parameters:**
  - `query`: Search text (optional)
  - `category`: Category filter (optional)
  - `state`: State filter (optional)
  - `min_amount`: Minimum amount (optional)
  - `max_amount`: Maximum amount (optional)
  - `page`: Page number (default: 1)
  - `page_size`: Items per page (default: 20)
- **Response:**
  ```json
  [
    {
      "id": "scholarship_id",
      "title": "Scholarship Title",
      "description": "Description",
      "provider": "Provider Name",
      "amount": 50000,
      "category": "SC",
      "state": "Karnataka",
      "eligibility_score": 0.85,
      "application_deadline": "2024-12-31T00:00:00",
      "application_link": "https://...",
      "source_url": "https://...",
      "created_at": "2024-01-01T00:00:00"
    }
  ]
  ```

### Get Scholarship Details
- **GET** `/api/v1/scholarships/{id}`
- **Response:** Same as single item in search results

### Get Recommended Scholarships
- **GET** `/api/v1/scholarships/recommended/list`
- **Headers:** `Authorization: Bearer <token>`
- **Query Parameters:**
  - `limit`: Number of results (default: 10, max: 50)
- **Response:** Array of scholarships with eligibility scores

