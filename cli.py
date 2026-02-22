
import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vidyasagar2005@",
    database="interview_db"
)
cur = db.cursor()

def log(entity, action, ref_id):
    cur.execute(
        "INSERT INTO AuditLogs(entity, action, ref_id) VALUES(%s,%s,%s)",
        (entity, action, ref_id)
    )
    db.commit()

def add_candidate():
    name = input("Name: ")
    email = input("Email: ")
    phone = input("Phone: ")
    exp = float(input("Experience (years): "))
    cur.execute(
        "INSERT INTO Candidates(full_name,email,phone,experience_years) VALUES(%s,%s,%s,%s)",
        (name, email, phone, exp)
    )
    db.commit()
    cid = cur.lastrowid
    log("Candidates", "INSERT", cid)
    print("Candidate added")

def add_recruiter():
    code = input("Recruiter Code: ")
    name = input("Name: ")
    email = input("Email: ")
    phone = input("Phone: ")
    cur.execute(
        "INSERT INTO Recruiters(recruiter_code,name,email,phone) VALUES(%s,%s,%s,%s)",
        (code, name, email, phone)
    )
    db.commit()
    rid = cur.lastrowid
    log("Recruiters", "INSERT", rid)
    print("Recruiter added")

def create_slot():
    rid = int(input("Recruiter ID: "))
    d = input("Date (YYYY-MM-DD): ")
    st = input("Start Time (HH:MM:SS): ")
    et = input("End Time (HH:MM:SS): ")
    cur.execute(
        "INSERT INTO InterviewSlots(recruiter_id,slot_date,start_time,end_time) VALUES(%s,%s,%s,%s)",
        (rid, d, st, et)
    )
    db.commit()
    sid = cur.lastrowid
    log("InterviewSlots", "INSERT", sid)
    print("Slot created")

def book_slot():
    slot = int(input("Slot ID: "))
    cand = int(input("Candidate ID: "))
    cur.execute(
        "INSERT INTO Bookings(slot_id,candidate_id) VALUES(%s,%s)",
        (slot, cand)
    )
    db.commit()
    bid = cur.lastrowid
    log("Bookings", "INSERT", bid)
    print("Slot booked")

def reports():
    cur.execute("SELECT status, COUNT(*) FROM Bookings GROUP BY status")
    for r in cur.fetchall():
        print(r)

while True:
    print("\n1. Add Recruiter\n2. Add Candidate\n3. Create Slot\n4. Book Slot\n5. Reports\n6. Exit")
    ch = input("Choice: ")
    if ch == '1':
        add_recruiter()
    elif ch == '2':
        add_candidate()
    elif ch == '3':
        create_slot()
    elif ch == '4':
        book_slot()
    elif ch == '5':
        reports()
    elif ch == '6':
        break
