from passlib.context import CryptContext
from models.user import User

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def hash_password(password):
    return pwd_context.hash(password)

def create_user(db, user_data):

    user = User(
        username=user_data.username,
        password=hash_password(user_data.password)
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user



def authenticate_user(
    db,
    username,
    password
):
    user = db.query(User).filter(
        User.username == username
    ).first()

    if not user:
        return None

    if not pwd_context.verify(
        password,
        user.password
    ):
        return None

    return user