from flask import Flask,render_template,jsonify,request
app=Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")
     #connecting frontend and backend without css

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/courses")
def courses():
    return render_template("courses.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/trainers")
def trainers():
    return render_template("trainers.html")

@app.route('/register', methods=["POST","GET"])# post:give the input as data to a backend or frontend
def register():
    if request.method=="POST":
        name=request.form["name"] #here form is an input which acts as a backend to get information from register.html
        email=request.form["email"]
        password=request.form["password"]
        dob=request.form["dob"]
        gender=request.form["gender"]
        course=request.form["course"]
        return render_template("register.html")

if __name__=='__main__':
    app.run(debug=True)


