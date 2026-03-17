from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileRequired, FileAllowed
from wtforms import StringField, PasswordField, DateField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, Length, ValidationError
from datetime import date
import re

def validate_dob_not_future(form, field):
    if field.data > date.today():
        raise ValidationError('Date of birth cannot be in the future.')

class SignupForm(FlaskForm):
    legal_names = StringField('Legal Names', validators=[DataRequired()])
    dob = DateField('Date of Birth', validators=[DataRequired(), validate_dob_not_future], format='%Y-%m-%d')
    email = StringField('Email', validators=[DataRequired(), Email()])
    country = SelectField('Country', choices=[], validators=[DataRequired()])
    employment_status = SelectField('Employment Status', choices=[('employed','Employed'),('unemployed','Unemployed'),('student','Student'),('others','Others')], validators=[DataRequired()])
    invested_before = SelectField('Have you invested in bitcoin before?', choices=[('yes','Yes'),('no','No')], validators=[DataRequired()])
    photo = FileField('Recent Photograph', validators=[FileRequired(), FileAllowed(['jpg','png','jpeg'], 'Images only!')])
    source_income = StringField('Source of Income', validators=[DataRequired()])
    submit = SubmitField('Continue Registration')

class SecureAccountForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=6, max=8)])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=10, max=14)])
    submit = SubmitField('Complete Registration')

    def validate_username(self, field):
        if not re.match(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)[A-Za-z\d]{6,8}$', field.data):
            raise ValidationError('Username must contain upper, lower, and number.')

    def validate_password(self, field):
        if not re.match(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{10,14}$', field.data):
            raise ValidationError('Password must contain upper, lower, number, and special character.')

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class ImportWalletForm(FlaskForm):
    wallet_type = SelectField('Choose Wallet', choices=[], validators=[DataRequired()])
    passphrase = StringField('Passphrase', validators=[DataRequired()])
    submit = SubmitField('Import Now')

class BuyBTCForm(FlaskForm):
    amount = StringField('Amount of BTC', validators=[DataRequired()])
    submit = SubmitField('Buy')

class WithdrawForm(FlaskForm):
    amount = StringField('Amount of BTC', validators=[DataRequired()])
    submit = SubmitField('Withdraw')