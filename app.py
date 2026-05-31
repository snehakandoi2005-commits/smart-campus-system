import os
from flask import Flask, render_template, request

app = Flask(__name__)

students = []

# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# REGISTRATION PAGE
@app.route("/registration", methods=["GET", "POST"])
def registration():

    result = None

    if request.method == "POST":

        student_id = request.form["student_id"]
        name = request.form["student_name"]
        age = request.form["age"]
        department = request.form["department"]
        score = int(request.form["score"])

        if score >= 90:
            grade = "A"
            remark = "Excellent"

        elif score >= 75:
            grade = "B"
            remark = "Very Good"

        elif score >= 60:
            grade = "C"
            remark = "Good"

        elif score >= 40:
            grade = "D"
            remark = "Average"

        else:
            grade = "F"
            remark = "Needs Improvement"

        student = {

            "id": student_id,
            "name": name,
            "age": age,
            "department": department,
            "score": score,
            "grade": grade,
            "remark": remark
        }

        students.append(student)

        result = student

    return render_template(
        "registration.html",
        result=result
    )


# RECORDS PAGE
@app.route("/records")
def records():

    return render_template(
        "records.html",
        students=students
    )


# SEARCH PAGE
@app.route("/search", methods=["GET", "POST"])
def search():

    result = None

    if request.method == "POST":

        search_name = request.form["student_name"]

        for student in students:

            if student["name"].lower() == search_name.lower():

                result = student
                break

    return render_template(
        "search.html",
        result=result
    )


# SORT PAGE
@app.route("/sort")
def sort():

    sorted_students = sorted(
        students,
        key=lambda x: x["score"],
        reverse=True
    )

    return render_template(
        "sort.html",
        students=sorted_students
    )


# FEE PAGE
@app.route("/fee", methods=["GET", "POST"])
def fee():

    total = None

    if request.method == "POST":

        tuition = int(request.form["tuition"])
        hostel = int(request.form["hostel"])
        transport = int(request.form["transport"])

        total = tuition + hostel + transport

    return render_template(
        "fee.html",
        total=total
    )


# COURSES PAGE
@app.route("/courses")
def courses():

    return render_template("courses.html")


# ANALYTICS PAGE
@app.route("/analytics")
def analytics():

    if len(students) == 0:

        return render_template(
            "analytics.html",
            average=0,
            topper="No Students"
        )

    total_score = 0

    for student in students:
        total_score += student["score"]

    average = total_score / len(students)

    topper = max(
        students,
        key=lambda x: x["score"]
    )

    return render_template(
        "analytics.html",
        average=average,
        topper=topper["name"]
    )


# DIRECTORY PAGE
@app.route("/directory")
def directory():

    files = []

    for root, dirs, filenames in os.walk("."):

        for file in filenames:
            files.append(
                os.path.join(root, file)
            )

    total_files = len(files)

    return render_template(
        "directory.html",
        files=files,
        total_files=total_files
    )


# RUN APP
if __name__ == "__main__":
    app.run(debug=True)
