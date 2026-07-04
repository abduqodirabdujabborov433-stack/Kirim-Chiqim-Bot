import sqlite3


DB_NAME = "database.db"

def create_table():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    # users
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullname TEXT,
            nickname TEXT,
            user_id INTEGER,
            username TEXT,
            balance INTEGER DEFAULT 0,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    # transactions
    cur.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT,
            amount INTEGER,
            description TEXT,
            user_id INTEGER,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()



def add_user(fullname, nickname, user_id,  username):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""INSERT INTO users (fullname, nickname, user_id,  username)
     VALUES (?, ?, ?, ?)""", (fullname, nickname, user_id,  username))
    conn.commit()
    conn.close()


  
def get_user_balance(user_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
    SELECT balance FROM users WHERE user_id = ?         
    """, (user_id,))
    data = cur.fetchone()
    conn.close()
    return data[0] if data else 0

def add_amount(user_id, amount, description):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""INSERT INTO transactions (
        type, amount, description, user_id
    ) VALUES (?, ?, ?, ?)""", ("Kirim", amount, description, user_id))

    conn.commit()
    conn.close()
    print(f"```'KIRIM'{amount, description, user_id}``` SAVED TO DATABASE")

def subtract_amount(user_id, amount, description):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""INSERT INTO transactions (
    type, amount, description, user_id
    ) VALUES (?, ?, ?, ?)""", ("Chiqim", amount, description, user_id))
    conn.commit()
    conn.close()
    print(f"```'CHIQIM'{amount, description, user_id}``` SAVED TO DATABASE")


def check_user(user_id):
    conn=sqlite3.connect(DB_NAME)
    cursor=conn.cursor()
    cursor.execute("""
        SELECT * FROM users WHERE user_id=?
    """,(user_id,))
    user=cursor.fetchone()
    conn.close()
    return user

def check_nickname(nickname):
    conn=sqlite3.connect(DB_NAME)
    cursor=conn.cursor()
    cursor.execute("""
        SELECT * FROM users WHERE nickname=?
    """,(nickname,))
    user=cursor.fetchone()
    conn.close()
    return user



def update_user_balance(new_balance, user_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
    
    UPDATE users SET balance = ? WHERE user_id = ?
            
    """, (new_balance, user_id,))
    conn.commit()
    conn.close()
    print(f"#{user_id} IDli foydalanuvchi balansi yangilandi!")


def get_income_by_user(user_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
    
    SELECT * FROM transactions WHERE user_id = ? AND type = 'Kirim'
                
    """, (user_id,))
    data = cur.fetchall()
    conn.close()
    return data

def get_expense_by_user(user_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
    
    SELECT * FROM transactions WHERE user_id = ? AND type = 'Chiqim'
                
    """, (user_id,))
    data = cur.fetchall()
    conn.close()
    return data

def clear_history(user_id):
    conn=sqlite3.connect(DB_NAME)
    cursor=conn.cursor()
    cursor.execute("""
        DELETE FROM transactions WHERE user_id=?
    """,(user_id,))
    cursor.execute("""
        DELETE FROM users WHERE user_id=?
    """,(user_id,))
    conn.commit()
    conn.close()

def delete_transaction(transactions_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
                   
    DELETE FROM transactions WHERE id = ?
    
    """, (transactions_id,))
    conn.commit()
    conn.close()
    print(f"#{transactions_id} IDli transaction o'chirildi")


def get_transaction(transaction_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        SELECT * FROM transactions WHERE id = ?
    """, (transaction_id,))
    data = cur.fetchone()
    conn.close()
    return data


def clear_incomes(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
                   
    DELETE FROM transactions WHERE user_id = ? AND type = 'Kirim'
    
    """, (user_id,))
    conn.commit()
    conn.close()
    print(f"#{user_id} IDli userning kirimlari o'chirildi")



def clear_expenses(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
                   
    DELETE FROM transactions WHERE user_id = ? AND type = 'Chiqim'
    
    """, (user_id,))
    conn.commit()
    conn.close()
    print(f"#{user_id} IDli transaction o'chirildi")
