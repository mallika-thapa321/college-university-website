from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

enrollments = db.Table(
    "enrollments",
    db.Column("user_id", db.Integer, db.ForeignKey("user.id")),
    db.Column("course_id", db.Integer, db.ForeignKey("course.id"))
)

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True)
    password = db.Column(db.String(200))
    role = db.Column(db.String(20), default="student")

    courses = db.relationship(
        "Course",
        secondary=enrollments,
        backref="students"
    )

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(150))
    description = db.Column(db.Text)

    date_created = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )