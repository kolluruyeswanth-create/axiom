from backend.app.database import SessionLocal, init_db 
from backend.app.models import Department, User 
 
 
def seed_departments_and_users() -> None: 
    init_db() 
 
    departments = [ 
        {'name': 'Production', 'manager': 'Anita Mehra'}, 
        {'name': 'Quality', 'manager': 'Rohit Sharma'}, 
        {'name': 'Maintenance', 'manager': 'Karan Patel'}, 
    ] 
 
    users = [ 
        {'name': 'Aman Verma', 'email': 'aman.verma@axiom.local', 'department': 'Production', 'role': 'admin'}, 
        {'name': 'Neha Singh', 'email': 'neha.singh@axiom.local', 'department': 'Quality', 'role': 'manager'}, 
        {'name': 'Vikram Nair', 'email': 'vikram.nair@axiom.local', 'department': 'Maintenance', 'role': 'user'}, 
    ] 
 
    with SessionLocal() as db: 
        department_map: dict[str, Department] = {} 
 
        for payload in departments: 
            department = db.query(Department).filter(Department.name == payload['name']).first() 
            if department is None: 
                department = Department(**payload) 
                db.add(department) 
                db.flush() 
            department_map[department.name] = department 
 
        for payload in users: 
            existing_user = db.query(User).filter(User.email == payload['email']).first() 
            if existing_user is not None: 
                continue 
 
            db.add( 
                User( 
                    name=payload['name'], 
                    email=payload['email'], 
                    department_id=department_map[payload['department']].id, 
                    role=payload['role'], 
                ) 
            ) 
 
        db.commit() 
 
 
if __name__ == '__main__': 
    seed_departments_and_users()
