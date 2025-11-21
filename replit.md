# Flask Movie Database Application

## Overview
A Python Flask web application that displays student information and a movie database. The application has two main pages:
- Home page (`/`) - Shows student name and ID with navigation to movie page
- Movie page (`/movie`) - Displays movie data from PostgreSQL database in a table format

## Project Architecture

### Technology Stack
- **Backend**: Python 3.11 + Flask
- **Database**: PostgreSQL (Replit managed)
- **Frontend**: Jinja2 templates with HTML/CSS

### Project Structure
```
.
├── app.py              # Main Flask application
├── templates/          # HTML templates
│   ├── index.html     # Home page template
│   └── movie.html     # Movie list template
├── requirements.txt    # Python dependencies
└── replit.md          # Project documentation
```

### Database Schema
**Table: movies**
- `MID` (INTEGER, PRIMARY KEY) - Movie ID
- `M_name` (VARCHAR) - Movie name
- `release_date` (DATE) - Release date
- `genre` (VARCHAR) - Movie genre
- `country` (VARCHAR) - Country of origin

## Recent Changes
- 2025-11-21: Initial project setup with Flask and PostgreSQL
- 2025-11-21: Created database schema and populated with 5+ movie records

## User Preferences
- Thai language support
- Simple, clean table design for displaying data
- Basic navigation between pages
