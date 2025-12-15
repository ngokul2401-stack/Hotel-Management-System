from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='dhanush155',
    database='hotel_db'
)

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def do_login():
    if request.form['user']=='admin' and request.form['pass']=='admin':
        return redirect('/dashboard')
    return 'Invalid Login'

@app.route('/dashboard')
def dashboard():
    cur = conn.cursor()
    cur.execute('SELECT * FROM rooms')
    rooms = cur.fetchall()
    return render_template('dashboard.html', rooms=rooms)

@app.route('/book', methods=['POST'])
def book():
    name = request.form['name']
    room = request.form['room']
    days = int(request.form['days'])

    cur = conn.cursor()
    cur.execute(
        'INSERT INTO bookings(name,room_no,days) VALUES(%s,%s,%s)',
        (name, room, days)
    )
    cur.execute(
        'UPDATE rooms SET status=\"Booked\" WHERE room_no=%s',
        (room,)
    )
    conn.commit()
    return redirect('/dashboard')

@app.route('/bill/<int:room_no>')
def bill(room_no):
    cur = conn.cursor()
    cur.execute('SELECT price FROM rooms WHERE room_no=%s', (room_no,))
    price = cur.fetchone()[0]

    cur.execute('SELECT days FROM bookings WHERE room_no=%s', (room_no,))
    days = cur.fetchone()[0]

    total = price * days
    return f'Total Amount for Room {room_no} = ₹{total}'

@app.route('/checkout/<int:room_no>')
def checkout(room_no):
    cur = conn.cursor()
    cur.execute('DELETE FROM bookings WHERE room_no=%s', (room_no,))
    cur.execute('UPDATE rooms SET status=\"Available\" WHERE room_no=%s', (room_no,))
    conn.commit()
    return redirect('/dashboard')

@app.route('/logout')
def logout():
    return redirect('/')

app.run(debug=True)
