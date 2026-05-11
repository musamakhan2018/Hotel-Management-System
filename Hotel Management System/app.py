
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

DATABASE = "hotel.db"

def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Customer(
        CustomerID INTEGER PRIMARY KEY AUTOINCREMENT,
        CustomerName TEXT NOT NULL,
        Phone TEXT,
        Email TEXT,
        Address TEXT
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Room(
        RoomID INTEGER PRIMARY KEY AUTOINCREMENT,
        RoomType TEXT,
        Price REAL,
        Status TEXT
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Reservation(
        ReservationID INTEGER PRIMARY KEY AUTOINCREMENT,
        CustomerID INTEGER,
        RoomID INTEGER,
        CheckInDate TEXT,
        CheckOutDate TEXT
    )
    ''')

    conn.commit()
    conn.close()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/add_customer', methods=['GET', 'POST'])
def add_customer():
    if request.method == 'POST':
        conn = get_connection()
        conn.execute(
            "INSERT INTO Customer(CustomerName, Phone, Email, Address) VALUES (?, ?, ?, ?)",
            (
                request.form['name'],
                request.form['phone'],
                request.form['email'],
                request.form['address']
            )
        )
        conn.commit()
        conn.close()
        return redirect('/customers')

    return render_template('add_customer.html')

@app.route('/customers')
def customers():
    conn = get_connection()
    customers = conn.execute("SELECT * FROM Customer").fetchall()
    conn.close()
    return render_template('customers.html', customers=customers)

@app.route('/add_room', methods=['GET', 'POST'])
def add_room():
    if request.method == 'POST':
        conn = get_connection()
        conn.execute(
            "INSERT INTO Room(RoomType, Price, Status) VALUES (?, ?, ?)",
            (
                request.form['room_type'],
                request.form['price'],
                request.form['status']
            )
        )
        conn.commit()
        conn.close()
        return redirect('/rooms')

    return render_template('add_room.html')

@app.route('/rooms')
def rooms():
    conn = get_connection()
    rooms = conn.execute("SELECT * FROM Room").fetchall()
    conn.close()
    return render_template('rooms.html', rooms=rooms)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
