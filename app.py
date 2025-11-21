from flask import Flask, render_template
import psycopg2
import os

app = Flask(__name__)

def get_db_connection():
    """Create and return a database connection"""
    try:
        database_url = os.environ.get('DATABASE_URL')
        if not database_url:
            raise ValueError("DATABASE_URL environment variable is not set. Please configure PostgreSQL database.")
        conn = psycopg2.connect(database_url)
        return conn
    except Exception as e:
        print(f"Database connection error: {e}")
        raise

def init_db():
    """Initialize database with movies table and sample data"""
    conn = get_db_connection()
    cur = conn.cursor()
    
    # Create movies table
    cur.execute('''
        CREATE TABLE IF NOT EXISTS movies (
            MID SERIAL PRIMARY KEY,
            M_name VARCHAR(255) NOT NULL,
            release_date DATE NOT NULL,
            genre VARCHAR(100) NOT NULL,
            country VARCHAR(100) NOT NULL
        )
    ''')
    
    # Check if table is empty
    cur.execute('SELECT COUNT(*) FROM movies')
    result = cur.fetchone()
    count = result[0] if result else 0
    
    # Only insert data if table is empty
    if count == 0:
        # Insert sample movie data
        movies_data = [
            ('Men in Black', '1997-07-02', 'Action/Comedy', 'USA'),
            ('The Matrix', '1999-03-31', 'Sci-Fi/Action', 'USA'),
            ('Inception', '2010-07-16', 'Sci-Fi/Thriller', 'USA'),
            ('Parasite', '2019-05-30', 'Drama/Thriller', 'South Korea'),
            ('Spirited Away', '2001-07-20', 'Animation/Fantasy', 'Japan'),
            ('The Shawshank Redemption', '1994-09-23', 'Drama', 'USA'),
            ('The Dark Knight', '2008-07-18', 'Action/Crime', 'USA')
        ]
        
        cur.executemany(
            'INSERT INTO movies (M_name, release_date, genre, country) VALUES (%s, %s, %s, %s)',
            movies_data
        )
    
    conn.commit()
    cur.close()
    conn.close()

@app.route('/')
def index():
    """Home page showing student information"""
    # TODO: Replace these with your actual information
    student_name = "Your Full Name"  # ⚠️ IMPORTANT: Replace with your actual name
    student_id = "Your Student ID"  # ⚠️ IMPORTANT: Replace with your actual student ID
    return render_template('index.html', name=student_name, student_id=student_id)

@app.route('/movie')
def movie():
    """Movie page displaying all movies from database"""
    conn = get_db_connection()
    cur = conn.cursor()
    
    # Query all movies
    cur.execute('SELECT MID, M_name, release_date, genre, country FROM movies ORDER BY MID')
    movies = cur.fetchall()
    
    cur.close()
    conn.close()
    
    return render_template('movie.html', movies=movies)

if __name__ == '__main__':
    # Initialize database on startup
    init_db()
    
    # Run Flask app
    # Note: For production deployment, use a WSGI server like gunicorn
    # Example: gunicorn -w 4 -b 0.0.0.0:5000 app:app
    app.run(host='0.0.0.0', port=5000, debug=False)
