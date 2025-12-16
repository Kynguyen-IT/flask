from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.modules.users.models import User
from app.modules.users.schema import UserSchema
from app.modules.users.exceptions import DuplicateError


user_schema = UserSchema()
users_schema = UserSchema(many=True)


def get_users():
    users = User.query.all()
    return users_schema.dump(users)


def create_user(data: dict):
    new_user = user_schema.load(data)
    try:
        new_user.save()
    except IntegrityError as err:
        db.session.rollback()
        raise DuplicateError() from err
    return user_schema.dump(new_user)


def get_user_by_id(user_id: int):
    user = User.query.get_or_404(user_id, description="User not found")
    return user_schema.dump(user)


