import os
from voice.voice_module import speak

FRONTEND_HTML = """
<!DOCTYPE html>
<html>
<head><title>{project_name}</title><link rel="stylesheet" href="style.css"></head>
<body>
<h1>{project_name} Dashboard</h1>
<div id="dashboard">CRUD + Reports placeholder</div>
<script src="script.js"></script>
</body>
</html>
"""

CSS_TEMPLATE="body{font-family:Arial;padding:20px;background:#f4f4f4;}h1{color:#333;}"
JS_TEMPLATE="console.log('Frontend loaded for {project_name}');"

BACKEND_TEMPLATE = """
from flask import Flask, request, jsonify
import sqlite3
app=Flask(__name__)
DB='database.db'
def init_db():
    conn=sqlite3.connect(DB)
    c=conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY,name TEXT,age INTEGER,grade TEXT)')
    c.execute('CREATE TABLE IF NOT EXISTS teachers(id INTEGER PRIMARY KEY,name TEXT,subject TEXT)')
    c.execute('CREATE TABLE IF NOT EXISTS employees(id INTEGER PRIMARY KEY,name TEXT,role TEXT)')
    conn.commit();conn.close()
@app.route('/students',methods=['GET','POST'])
def students():conn=sqlite3.connect(DB);c=conn.cursor()
if request.method=='POST':d=request.json;c.execute('INSERT INTO students(name,age,grade) VALUES(?,?,?)',(d['name'],d['age'],d['grade']));conn.commit();conn.close();return jsonify({'status':'success'})
c.execute('SELECT * FROM students');r=c.fetchall();conn.close();return jsonify(r)
@app.route('/teachers',methods=['GET','POST'])
def teachers():conn=sqlite3.connect(DB);c=conn.cursor()
if request.method=='POST':d=request.json;c.execute('INSERT INTO teachers(name,subject) VALUES(?,?)',(d['name'],d['subject']));conn.commit();conn.close();return jsonify({'status':'success'})
c.execute('SELECT * FROM teachers');r=c.fetchall();conn.close();return jsonify(r)
@app.route('/employees',methods=['GET','POST'])
def employees():conn=sqlite3.connect(DB);c=conn.cursor()
if request.method=='POST':d=request.json;c.execute('INSERT INTO employees(name,role) VALUES(?,?)',(d['name'],d['role']));conn.commit();conn.close();return jsonify({'status':'success'})
c.execute('SELECT * FROM employees');r=c.fetchall();conn.close();return jsonify(r)
if __name__=='__main__':init_db();app.run(debug=True)
"""

README_TEMPLATE = "# {project_name}\nFully auto-generated MCA-level project."

def generate_project(project_name="MCA Project"):
    project_path=os.path.join("projects",project_name)
    os.makedirs(project_path,exist_ok=True)
    frontend=os.path.join(project_path,"frontend")
    backend=os.path.join(project_path,"backend")
    os.makedirs(frontend,exist_ok=True)
    os.makedirs(backend,exist_ok=True)
    with open(os.path.join(frontend,"index.html"),"w") as f:f.write(FRONTEND_HTML.format(project_name=project_name))
    with open(os.path.join(frontend,"style.css"),"w") as f:f.write(CSS_TEMPLATE)
    with open(os.path.join(frontend,"script.js"),"w") as f:f.write(JS_TEMPLATE.format(project_name=project_name))
    with open(os.path.join(backend,"app.py"),"w") as f:f.write(BACKEND_TEMPLATE)
    with open(os.path.join(project_path,"README.md"),"w") as f:f.write(README_TEMPLATE.format(project_name=project_name))
    speak(f"Project {project_name} generated successfully!")
    return f"Project {project_name} generated at {project_path}"
