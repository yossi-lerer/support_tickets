import mysql.connector

def mydb():
  mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="kodkod",
    db="support_tickets_db"
    )
  return mydb

def create_tables():
    sql_query('''CREATE TABLE IF NOT EXISTS tickets(  
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100),
    title VARCHAR(150),
    description TEXT,
    priority VARCHAR(10),
    status VARCHAR(20)
    );''', commit=True)
    sql_query('''CREATE TABLE IF NOT EXISTS status_history(  
    id INT AUTO_INCREMENT PRIMARY KEY,
    ticket_id INT,
    old_status VARCHAR(20),
    new_status VARCHAR(20)
    );''', commit=True)
    
def sql_query(query, data=None, last_id=None, commit=None):
  try:
    db = mydb()
    mycursor = db.cursor(buffered=True)
    mycursor.execute(query, data)
    if commit:
      db.commit()
    if last_id:
      return mycursor.lastrowid
    return mycursor.fetchall()
  finally:
    db.close()