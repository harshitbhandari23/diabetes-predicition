from flask import Flask,request,render_template,redirect,url_for
import pandas as pd
import joblib

model = joblib.load("model.pkl")
scale = joblib.load("scale.pkl")
app=Flask(__name__)
@app.route("/")
def home():
    return render_template("home.html")
@app.route("/form",methods=["GET","POST"])
def inp():
    if request.method=='POST':
        p=int(request.form['pregnancies'])
        g=int(request.form['glucose'])
        bp=int(request.form['bloodpressure'])
        st=int(request.form['skinthickness'])
        ins=int(request.form['insulin'])
        bmi=float(request.form['bmi'])
        dpf=float(request.form['dpf'])
        age=int(request.form['age'])
        data=pd.DataFrame([[p,g,bp,st,ins,bmi,dpf,age]])
        normdata=scale.transform(data)
        pred=model.predict(normdata)
        res=""
        if pred[0]==1:
            res="diabetic"
        else:
            res="non diasbetic"
        return redirect(url_for("display",predict=res))


    return render_template('form.html')
@ app.route("/result/<predict>")
def display(predict):
    return render_template("result.html",predict=predict)
if __name__=="__main__":
    app.run()