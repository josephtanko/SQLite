import sqlite3

def conn_db(): # conn* - > connect
    return sqlite3.connect("my_DataBase.db")

def init_db():
    with conn_db() as conn:
        cur = conn.cursor() # cur* - > cursor
        cur.execute("""CREATE TABLE IF NOT EXISTS Users(id INTEGER PRIMARY KEY AUTOINCREMENT, Name TEXT, Date_of_Birth TEXT, Email TEXT)""") #'IF NOT EXISTS' ensures we do not have conflicts every time we run the script.py

def add_users(user_dict: dict):
    with conn_db() as conn:
        cur = conn.cursor()
        cur.execute("INSERT INTO Users (Name, Date_of_Birth, Email) VALUES (?, ?, ?)", (user_dict.get("Name"), user_dict.get("Date_of_Birth"), user_dict.get("Email")))

def get_users():
    with conn_db() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM Users") # use '*' to print all rows i.e: 'SELECT * FROM Users ORDER BY -- ',
        row = cur.fetchall()
    return row
    # an alternative way to fetch all rows from the Users table is to use 
    # data = conn.execute("SELECT * FROM Users").fetchall() which returns a list of tuples
    # each tuple represents a row in the table.

def get_id():
    with conn_db() as conn:
        cur = conn.cursor()
        cur.execute("SELECT id FROM Users")  
        ids = cur.fetchall()
        id_list = [id[0] for id in ids]
    return id_list
    # an alternative way to fetch a single column directly as a list of ints instead of a list of tuples is to use 
    # conn.row_factory = lambda cursor, row: row[0] before executing the query, 
    # then use 'data = conn.execute("SELECT id FROM table").fetchall()' to get a list of ints directly. 
    # However, in this case, we are fetching all rows and converting them to a list of ints using a list comprehension.

def get_id_row(user_id: int):
    with conn_db() as conn: 
        conn.row_factory = sqlite3.Row # allows us to return a row as a dict instead of a tuple
        cur = conn.execute("SELECT * FROM Users WHERE id = ?",(user_id,))
        id_row = cur.fetchone()
        if id_row is None:
            return None
    return dict(id_row)
    # another way to manage the database connection is by using a context manager 
    # 'with get_db_conn() as conn:', the 'with' statement automatically closes the connection when done.
    
def update_id_row(user_id: int, new_data: dict):
    with conn_db() as conn:
        cur = conn.cursor()
        cur.execute("UPDATE Users SET Name = ?, Date_of_Birth = ?, Email = ? WHERE id = ?", (new_data.get("Name"), new_data.get("Date_of_Birth"), new_data.get("Email"), user_id))
    # when using the UPDATE statement, we need to specify the WHERE clause to update the correct row.
    # using placeholders (the '?' symbols) in an SQL statement helps prevent SQL injection attacks 
    # by separating the SQL code from the data being inserted.
        
def delete_id_row(user_id: int):
    with conn_db() as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM Users WHERE id = ?",(user_id,))
    # if we wanted to delete a certain column instead of a row, we would use the ALTER TABLE statement to drop the column
    # the sqlite3 module does not support dropping columns directly, so we would need to create a new table without the column 
    # and copy the data over.


#add_to_Users()
#print("successfully added user:",user.get("Name"),"to my_db.db")
#user = [] #lists can be used but decided to use a dict for specified fields

#res = cursor.execute("SELECT Date_of_Birth FROM Users")
#Item = res.fetchall()
#print(Item) #prints the selected row

#UPDATE
#asks the user to enter the Id of user they want to update
#return that row as a list

#ask the user what they would like to append

