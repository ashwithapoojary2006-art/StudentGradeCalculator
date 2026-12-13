
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    subject_count = 5

    if request.method == "POST":
        try:
            name = request.form["name"]
            usn = request.form["usn"]
            subject_count = int(request.form["subject_count"])

            if not 1 <= subject_count <= 15:
                raise ValueError

            marks = []
            maximum = []

            for i in range(1, subject_count + 1):
                mark = float(request.form[f"sub{i}"])
                max_mark = float(request.form[f"max{i}"])

                if max_mark <= 0 or mark < 0 or mark > max_mark:
                    raise ValueError

                marks.append(mark)
                maximum.append(max_mark)

            total = sum(marks)
            max_total = sum(maximum)
            percentage = total / max_total * 100

            failed = any(
                (m / mx) * 100 < 35
                for m, mx in zip(marks, maximum)
            )

            if failed:
                grade, status = "F", "Fail"
            elif percentage >= 90:
                grade, status = "A+", "Pass"
            elif percentage >= 80:
                grade, status = "A", "Pass"
            elif percentage >= 70:
                grade, status = "B", "Pass"
            elif percentage >= 60:
                grade, status = "C", "Pass"
            elif percentage >= 50:
                grade, status = "D", "Pass"
            else:
                grade, status = "E", "Pass"

            result = {
                "name": name,
                "usn": usn,
                "total": round(total, 2),
                "max_total": round(max_total, 2),
                "percentage": round(percentage, 2),
                "grade": grade,
                "status": status
            }

        except (ValueError, KeyError):
            result = {
                "error": "Please enter valid subject details and marks."
            }

    return render_template(
        "index.html",
        result=result,
        subject_count=subject_count
    )


if __name__ == "__main__":
    app.run(debug=True)

