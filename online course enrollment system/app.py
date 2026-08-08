from flask import Flask, render_template, request, redirect, url_for
from bson.objectid import ObjectId
from db_config import get_database


app= Flask(__name__)#creates an object
db=get_database()

@app.route("/")
def main():
    return render_template("main.html")

@app.route("/courselist",methods=["GET","POST"])
def courselist():
    course= db.course_details.find()
    if request.method=="POST":
        return redirect(url_for("add_student"))
    return render_template("courselist.html",course=course)

@app.route("/studentinput",methods=["GET","POST"])
def add_student():
    if request.method=="POST":
        db.student_details.insert_one({
            "name":request.form["name"],
            "course":request.form["course"],
            "age":int(request.form["age"])
        })
        return redirect(url_for("thankyou"))
    return render_template("studentinput.html")

@app.route("/thankyou")
def thankyou():
    return render_template("thankyou.html")

#admin code

@app.route("/adminlogin", methods=["GET","POST"])
def adminlogin():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username == "admin" and password == "admin123":
            return redirect(url_for("admindashboard"))
    return render_template("adminlogin.html")

@app.route("/admindashboard")
def admindashboard():
    return render_template("admindashboard.html")

#course code

@app.route("/courselist2")
def courselist2():
    course= db.course_details.find()
    return render_template("courselist2.html",course=course)

@app.route("/courseinput",methods=["GET","POST"])
def add_course():
    if request.method=="POST":
        db.course_details.insert_one({
            "name":request.form["name"],
            "completiontime":int(request.form["completiontime"]),
            "lecturer":request.form["lecturer"],
            "description":request.form["description"]
        })
        return redirect(url_for("courselist2"))
    return render_template("courseinput.html")

@app.route("/courseedit/<id>", methods=["GET","POST"])
def edit_course(id):
    course= db.course_details.find_one({"_id": ObjectId(id)})
    if request.method=="POST":
        db.course_details.update_one({"_id": ObjectId(id)},{
            "$set":{
                "name":request.form["name"],
                "completiontime":int(request.form["completiontime"]),
                "lecturer":request.form["lecturer"],
                "description":request.form["description"]
            }
        })
        return redirect(url_for("courselist2"))
    return render_template("courseedit.html",course=course)

@app.route("/deletecourse/<id>")
def delete_course(id):
    course= db.course_details.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("courselist2"))
    
#student code

@app.route("/studentindex")
def studentindex():
    students= db.student_details.find()
    return render_template("studentindex.html",students=students)

@app.route("/studentedit/<id>", methods=["GET","POST"])
def edit_student(id):
    student= db.student_details.find_one({"_id": ObjectId(id)})
    if request.method=="POST":
        db.student_details.update_one({"_id": ObjectId(id)},{
            "$set":{
                "name":request.form["name"],
                "course":request.form["course"],
                "age":int(request.form["age"])
            }
        })
        return redirect(url_for("studentindex"))
    return render_template("studentedit.html",student=student)

@app.route("/deletestudent/<id>")
def delete_student(id):
    student= db.student_details.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("studentindex"))
    
if __name__=="__main__":
    app.run(debug=True)