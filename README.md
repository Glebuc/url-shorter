# URL Shortener Service

A FastAPI-based URL shortening service that allows users to convert long URLs into short, manageable links.

## Overview

This project is a URL shortening service that takes long URLs and generates short, unique aliases (slugs) that redirect to the original URLs. The service follows modern web development practices and is designed to be scalable and efficient.

## Features

- Generate short URLs from long URLs
- Redirect short URLs to their original destinations
- Random slug generation using alphanumeric characters
- Async database operations with SQLAlchemy
- PostgreSQL database backend
- Docker containerization for easy deployment

## Project Structure

```
url-shorter/
├── app/
│   ├── main.py                 # FastAPI application and API routes
│   ├── service.py              # Business logic layer
│   ├── utils.py                # Utility functions (slug generation)
│   └── database/
│       ├── db.py              # Database connection configuration
│       ├── crud.py            # Create, Read, Update, Delete operations
│       └── models.py          # Database models
├── docker-compose.yaml        # Docker configuration for services
├── pyproject.toml             # Project dependencies and metadata
└── README.md                  # This file
```

## API Endpoints

- **POST /short_url** - Generate a short URL
  - Request Body: `{"long_url": "https://example.com/very/long/url"}`
  - Response: Short URL object with the generated slug

- **GET /{slug}** - Redirect to the original URL
  - Path Parameter: `slug` - The short URL identifier
  - Response: Redirects to the original URL

## Installation and Setup

### Steps

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/url-shorter.git
   cd url-shorter
   ```

2. Start the PostgreSQL database using Docker Compose:
   ```bash
   docker-compose up -d
   ```

3. Install dependencies using uv (or pip):
   ```bash
   uv sync  # or pip install -r requirements.txt if using pip
   ```

4. Run the application:
   ```bash
   uv run uvicorn app.main:app --reload
   ```

The application will be available at `http://localhost:8000`.

## Configuration

The database connection is configured in `app/database/db.py`:
- Host: `db` (within Docker network)
- Port: `6432` (mapped from PostgreSQL default port 5432)
- Database: `short_url`
- User: `postgres`
- Password: `localhost`

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.