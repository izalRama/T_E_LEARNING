from flask import Blueprint, render_template, redirect, request, url_for, flash, session

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    session["user_id"] = "4d515167-b2ec-4814-a21a-ccbe4958a512"
    session["role"] = "admin"
    session["role_admin"] = "admin"
    session["role_dosen"] = "admin"
    session["status"] = "active"

    return redirect(url_for("penilaian_akhir.index"))

