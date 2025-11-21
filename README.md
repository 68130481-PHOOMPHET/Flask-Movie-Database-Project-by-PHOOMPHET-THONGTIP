# Flask Movie Database Application

## Project Overview
A simple web application built with Python Flask that displays student information and a movie database stored in PostgreSQL.

## Features
- **Home Page (/)**: Displays student name and ID with a link to the movie database
- **Movie Page (/movie)**: Shows all movies from the database in a formatted table
- **Database**: PostgreSQL database with 7 pre-populated movie records

## Database Schema

**Table Name:** `movies`

| Column | Type | Description |
|--------|------|-------------|
| MID | SERIAL PRIMARY KEY | Movie ID (auto-increment) |
| M_name | VARCHAR(255) | Movie name |
| release_date | DATE | Release date |
| genre | VARCHAR(100) | Movie genre |
| country | VARCHAR(100) | Country of origin |

## Sample Data (7 movies included)
1. Men in Black (1997-07-02, Action/Comedy, USA)
2. The Matrix (1999-03-31, Sci-Fi/Action, USA)
3. Inception (2010-07-16, Sci-Fi/Thriller, USA)
4. Parasite (2019-05-30, Drama/Thriller, South Korea)
5. Spirited Away (2001-07-20, Animation/Fantasy, Japan)
6. The Shawshank Redemption (1994-09-23, Drama, USA)
7. The Dark Knight (2008-07-18, Action/Crime, USA)

## Setup Instructions

### 1. Prerequisites
- Python 3.11+
- PostgreSQL database (automatically configured in Replit)

### 2. Install Dependencies
```bash
pip install flask psycopg2-binary
```

Or using uv (Replit default):
```bash
uv add flask psycopg2-binary
```

### 3. Configure Your Student Information
**⚠️ IMPORTANT:** Edit `app.py` and replace the placeholder values:

```python
student_name = "Your Full Name"  # Replace with your actual name
student_id = "Your Student ID"   # Replace with your actual student ID
```

### 4. Environment Variables
The application requires a `DATABASE_URL` environment variable. In Replit, this is automatically configured when you create a PostgreSQL database.

### 5. Run the Application
```bash
python app.py
```

The application will:
1. Create the `movies` table if it doesn't exist
2. Populate it with sample data (if empty)
3. Start the web server on `http://0.0.0.0:5000`

## File Structure
```
.
├── app.py                  # Main Flask application
├── templates/
│   ├── index.html         # Home page template
│   └── movie.html         # Movie list page template
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── replit.md              # Replit project documentation
```

## Routes

### `/` (Home Page)
- Displays student name and ID
- Provides a button/link to navigate to the movie database

### `/movie` (Movie Database)
- Queries all movies from the PostgreSQL database
- Displays results in an HTML table with columns: MID, Movie Name, Release Date, Genre, Country
- Shows total count of movies

## Technologies Used
- **Backend Framework**: Flask 3.1.2
- **Database**: PostgreSQL
- **Database Driver**: psycopg2-binary 2.9.11
- **Template Engine**: Jinja2 (included with Flask)
- **Frontend**: HTML5, CSS3

## Development Notes

### Database Connection
The application uses `psycopg2` to connect to PostgreSQL using the `DATABASE_URL` environment variable. Connection handling includes:
- Error checking for missing database URL
- Graceful error messages
- Proper connection cleanup (closing cursors and connections)

### Production Deployment
For production deployment on Replit:
1. Set `debug=False` in `app.py` (already configured)
2. Consider using a production WSGI server like Gunicorn:
   ```bash
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

### Security Considerations
- Debug mode is disabled for security
- No hardcoded credentials (uses environment variables)
- SQL injection protection via parameterized queries
- Proper error handling to prevent information leakage

## Testing

### Test Home Page
```bash
curl http://localhost:5000/
```

### Test Movie Database Page
```bash
curl http://localhost:5000/movie
```

## Troubleshooting

### Database Connection Error
- **Error**: "DATABASE_URL environment variable is not set"
- **Solution**: Ensure PostgreSQL database is created in Replit. Go to Tools → Database → Create PostgreSQL Database

### No Movies Displayed
- Check database connection
- Verify the `movies` table was created: Use the Replit Database tool to inspect tables

### Port Already in Use
- **Error**: "Address already in use"
- **Solution**: Stop any running Flask processes or change the port in `app.py`

## Assignment Submission Checklist

- [x] Database table created with correct schema (MID, M_name, release_date, genre, country)
- [x] At least 5 movies populated in database (7 included)
- [x] Home page (/) shows student name and ID
- [x] Home page includes link to /movie page
- [x] Movie page (/movie) queries and displays data in table format
- [ ] Replace placeholder student name/ID with your actual information
- [ ] Create GitHub repository with code
- [ ] Create PDF documentation showing:
  - Database schema
  - Screenshots of both pages
  - Description of implementation process
  - Test results

## Author
Remember to update the student information in `app.py` before submission!

## License
Educational project - Free to use for academic purposes
