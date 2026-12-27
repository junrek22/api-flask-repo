from flask import Blueprint, request, jsonify

from app.controllers.user_controller import (
    get_Users,
    create_Users,
    get_User,
    update_user,
    delete_user
)

# # Initialize Blueprint
user_routes = Blueprint(
    "user_routes",
    __name__
)


# # GET - Fetch all users
@user_routes.route("/Users", methods=["GET"])
def AllUsers():
    result = get_Users()

    return jsonify(result), 200

# POST - Create user
@user_routes.route("/CreateUser", methods=["POST"])
def InsertUser():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"message" : "Creating User failed."}), 404

    result = create_Users(data)

    return jsonify({"message" : "User created succesfully.", "data" : result}), 200



# GET - Get User By Id 
@user_routes.route("/GetUser/<int:student_id>", methods=["GET"])
def GetUserById(student_id):
    result = get_User(student_id)

    return jsonify(result), 201


# DELETE - Delete user
@user_routes.route("/DelUser/<int:student_id>", methods=["DELETE"])
def DeleteAUser(student_id):

    result = delete_user(student_id)

    if not result:
       return jsonify({"message" : "Delete User failed."}), 404

    return jsonify({"message" : "User deleted successfully."}), 201


# PUT - Update User
@user_routes.route("/UpdateUser/<int:student_id>", methods=["PUT"])
def UpdateAUser(student_id):

    data = request.get_json(silent=True)

    result = update_user(data, student_id)

    if not result:
        return jsonify({"Message" : "Update User failed."}), 404

    return jsonify({"message " : "User Updated Successfully."}), 201



