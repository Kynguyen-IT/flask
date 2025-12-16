from flask import Blueprint, request, jsonify
from marshmallow import ValidationError

from app.modules.users.service import get_users, create_user, get_user_by_id
from app.modules.users.exceptions import DuplicateError

users_bp = Blueprint('users', __name__, url_prefix='/api/users')

@users_bp.route('', methods=['GET'])
def get_users_route():
    return jsonify(get_users()), 200

@users_bp.route('', methods=['POST'])
def create_user_route():
    json_data = request.get_json()
    if not json_data:
        return jsonify({"message": "No input data provided"}), 400

    try:
        created_user = create_user(json_data)
        return created_user, 201
    except DuplicateError as err:
        return jsonify(err.payload()), err.status_code
    except ValidationError as err:
        return jsonify(err.messages), 422
    except Exception as e:
        return jsonify({"message": str(e)}), 500

@users_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    return get_user_by_id(user_id), 200