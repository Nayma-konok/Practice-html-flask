from flask import Flask,render_template

app=Flask(__name__)

@app.route("/home")
def home():
    return render_template("tutorial.html")

@app.route("/about/")
def about():
    return render_template("about.html")

if __name__=="__main__":
    app.run(debug=True, port=5000) #by default flask use 5000 port,we could mention the port number