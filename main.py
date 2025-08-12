from flask import Flask,render_template,request,url_for
from smtplib import SMTP
import os
from dotenv import load_dotenv
load_dotenv()
EMAIL = os.environ['Email']
PASSWORD = os.environ["password"]
TO_EMAIL = os.environ["To_email"]
app = Flask(__name__)



@app.route("/",methods = ['POST','GET'])
def home():

    if request.method == "POST":
        with SMTP("smtp.gmail.com", port=587) as mail:
            mail.starttls()
            mail.login(EMAIL, PASSWORD)
            mail.sendmail(EMAIL,TO_EMAIL, msg=f"subject:Portfolio Contact Person\n\n  Name: {request.form['name']}\n Email: {request.form['email']}\n  Message: {request.form['message']}")
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)