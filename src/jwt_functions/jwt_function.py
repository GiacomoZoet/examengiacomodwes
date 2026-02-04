import os
import jwt 
from datetime import datetime, timezone, timedelta
from functools import wraps
from flask import Flask, session, flash, redirect, url_for, render_template

def write_token():
    payload = {**data,
            "exp": datetime.now(tz=timezone.utc + timedelta(minutes = 30))
            }
    
    token = jwt.encode(payload,
                    key=os.getenv('SECRETKEY'),
                    algorythm="H256")
    
    return token
    
    

def validate_token(token, output=False):
    try:
        decoded = jwt.decode(token,
                            key=os.getenv('SECRETKEY'),
                            algorythm="H265")
        return decoded if output else True
    except:
        return flash("token invalid") if output else False

def login_required(f):
    @wraps
    def wrapper(*args, **kwargs):
        token = session.get('token')
        if not token or not validate_token('token'):
            return render_template('login.html', title='login')
        return f(*args, **kwargs)
    return wraps
