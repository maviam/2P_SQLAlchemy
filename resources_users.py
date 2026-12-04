from sqlalchemy.orm import sessionmaker
from models import User, db

def register_user(u: User):
    Session = sessionmaker() # Variável que permite criar uma conexão

    # Context Manager
    with Session(bind=db) as session:
        user_found = session.query(User).filter(User.username==u.username).first()
        # SELECT * FROM users WHERE username = u.username LIMIT 1
        if user_found:
            raise ValueError("Already exists an user with this username")
        else:
            try:
                session.add(u)
                session.commit()
                print("User created with success")
            except Exception as e:
                session.rollback()
                print(f"Error: {e}")

nu = User("admin","Administrator",True,True)
register_user(nu)