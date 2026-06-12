from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileRequired
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired('email field is required'), Email('Email is not valid')])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField('Login')

class UplosdForm(FlaskForm):
    file= FileField("Choose File", validators=[FileRequired()])
    submit= SubmitField('Upload')