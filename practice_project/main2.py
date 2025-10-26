from flask import Flask,render_template

app=Flask(__name__)

@app.route("/")
def home():
    return render_template("word.html")

@app.route("/api/v1/<word>/")
def api(word):
    defination=word.upper()
    rslt_dict= {'word':word,'defination':defination}
    return rslt_dict

if __name__=="__main__":
    app.run(debug=True, port=5001) 