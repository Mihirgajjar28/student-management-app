from flask import *
import sqlite3

app=Flask(__name__)

#db connection 
def get_db():
    db = sqlite3.connect("students.db")
    db.row_factory = sqlite3.Row
    return db

#generate db

def init_db():
    
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY ,
            name TEXT,
            age TEXT,
            course TEXT
        )
    ''')
    conn.commit()
    conn.close()

#home page

@app.route('/')
def index():
    conn = get_db()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return render_template("index.html", students=students)
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        course = request.form['course']

        conn = get_db()
        conn.execute("INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
                     (name, age, course))
        conn.commit()
        conn.close()

        return redirect('/')
    return render_template("add.html" )

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db()
    conn.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):

    if request.method == 'POST':
        conn = get_db()

        name = request.form.get('name')
        age = request.form.get('age')
        course = request.form.get('course')

        

        conn.execute(
            "UPDATE students SET name=?, age=?, course=? WHERE id=?",
            (name, age, course, id)
        )
        conn.commit()
        conn.close()

        

        return redirect('/')

    # GET request
    conn = get_db()
    student = conn.execute(
        "SELECT * FROM students WHERE id=?",
        (id,)
    ).fetchone()
    conn.close()

    return render_template("update.html", student=student)


if __name__ == "__main__":
    init_db()
    app.run(debug=True)