from flask import Flask,render_template
import pandas as pd

app=Flask(__name__)

df=pd.read_csv("practice_project\dictionary.csv")

@app.route("/")
def home():
    return render_template("word.html")

@app.route("/api/v1/<word>/")
def api(word):
    definition=df.loc[df["word"]==word]["definition"].squeeze()
    rslt_dict= {'word':word,'definition':definition}
    return rslt_dict

if __name__=="__main__":
    app.run(debug=True, port=5001)