from datetime import datetime

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_user, logout_user

from data import db_session
from data.users import Users

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method== "POST":
        name= request.form.get("name")
        password = request.form.get("password")

        if not all([name, password]):
            flash("ERROR")

