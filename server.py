from fastapi import FastAPI, HTTPException
from dels import sql_query, create_tables
app = FastAPI()

create_tables()

@app.post("/tickets")
def create_ticket(customer_name, title, description, priority, status):
    return sql_query("INSERT INTO `tickets`(`customer_name`,`title`,`description`,`priority`,`status`) VALUES(%s, %s, %s, %s, %s);", (customer_name, title, description, priority, status), last_id=True, commit=True)

@app.get("/tickets")
def create_ticket():
    return sql_query("SELECT * FROM tickets;")

@app.get("/tickets/{ticket_id}")
def create_ticket(ticket_id):
    ticket = sql_query("SELECT * FROM tickets WHERE id = %s;", (ticket_id,))
    if ticket == []:
        raise HTTPException(status_code=404, detail="ticket not found")
    return ticket
    
