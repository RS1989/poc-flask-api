from datetime import timedelta
import os
from flask import Flask, jsonify, request
from flask_jwt_extended import (
    JWTManager, create_access_token, jwt_required, get_jwt_identity
)
from flasgger import Swagger
from dotenv import load_dotenv
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select

from db import get_session
from repository import UserRepository
from logic.auth import AuthLogic
from logic.user import UserLogic

load_dotenv()

app = Flask(__name__)

app.config["JWT_SECRET_KEY"] = os.environ.get("JWT_SECRET_KEY", "dev-change-me")
expire_hours = int(os.environ.get("JWT_EXPIRES_HOURS", "8"))
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=expire_hours)

jwt = JWTManager(app)

swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {"title": "POC Flask API", "version": "1.0.0"},
    "securityDefinitions": {
        "Bearer": {
            "type": "apiKey",
            "name": "Authorization",
            "in": "header",
            "description": "Use: Bearer <JWT>"
        }
    }
})

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/users")
@jwt_required()
def users():
    """
    list users
    ---
    tags: [users]
    security:
      - Bearer: []
    responses:
      200:
        description: Users list
        schema:
          type: array
          items:
            type: object
            properties:
              id: {type: integer}
              username: {type: string}
    """
    s = next(get_session())
    repo = UserRepository(s)
    user_logic = UserLogic(repo)
    users = user_logic.get_all()
    return jsonify([u.to_dict() for u in users])

@app.post("/users")
@jwt_required()
def create_user():
    """
    create user
    ---
    tags: [users]
    security:
      - Bearer: []
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required: [username, password]
          properties:
            username: { type: string, example: "john" }
            password: { type: string, example: "secret" }
    responses:
      201:
        description: Created
        schema:
          type: object
          properties:
            ok: { type: boolean }
      400: { description: Bad request }
      401: { description: Missing or invalid token }
      409: { description: Username already exists }
    """
    s = next(get_session())
    repo = UserRepository(s)
    user_logic = UserLogic(repo)

    data = request.get_json(silent=True) or {}
    username = data.get("username")
    password = data.get("password")
    if not username or not password:
        return {"error": "username and password are required"}, 400

    try:
        user_logic.create_user(username, password)
        s.commit()
    except IntegrityError:
        s.rollback()
        return {"error": "username already exists"}, 409

    return {"ok": True}, 201

@app.post("/auth/login")
def login():
    """
    login
    ---
    tags: [auth]
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required: [username, password]
          properties:
            username: {type: string, example: admin}
            password: {type: string, example: admin123}
    responses:
      200:
        description: JWT token
        schema:
          type: object
          properties:
            access_token: {type: string}
      401:
        description: invalid credentials
    """
    s = next(get_session())
    repo = UserRepository(s)
    auth_logic = AuthLogic(repo)

    data = request.get_json(silent=True) or {}
    username = data.get("username")
    password = data.get("password")

    user = auth_logic.authenticate(username, password)
    if not user:
        return {"error": "invalid credentials"}, 401

    token = create_access_token(
        identity=user.username,
        additional_claims={"username": user.username}
    )
    return {"access_token": token}

@app.get("/auth/verify")
@jwt_required()
def verify():
    """
    verify token
    ---
    tags: [auth]
    security:
      - Bearer: []
    responses:
      200:
        description: Auth result
        schema:
          type: object
          properties:
            authenticated: {type: boolean}
            user: {type: string}
      401:
        description: Missing or invalid token
    """
    return {"authenticated": True, "user": get_jwt_identity()}

@jwt.unauthorized_loader
def _missing_token(err_msg):
    return jsonify(error="missing or invalid Authorization header", detail=err_msg), 401

@jwt.invalid_token_loader
def _invalid_token(err_msg):
    return jsonify(error="invalid token", detail=err_msg), 422

if __name__ == "__main__":
    import sys
    port = int(os.environ.get("PORT", "5000"))
    if len(sys.argv) > 2 and sys.argv[1] == "--port":
        port = int(sys.argv[2])
    app.run(host="0.0.0.0", port=port, debug=True)
