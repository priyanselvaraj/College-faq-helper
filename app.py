from flask import Flask, render_template, request

app = Flask(__name__)

faq_data = {
    "library": {
        "answer": "The college library opens at 9:00 AM and closes at 5:00 PM.",
        "source": "Library Information"
    },
    "exam": {
        "answer": "The examination schedule will be announced by the college.",
        "source": "Exam Information"
    },
    "attendance": {
        "answer": "Students must maintain at least 75% attendance.",
        "source": "Attendance Information"
    },
    "bus": {
        "answer": "Students can apply for a college bus pass through the transport office.",
        "source": "Bus Pass Information"
    },
    "hostel": {
        "answer": "For hostel details, contact the college hostel office.",
        "source": "Hostel Information"
    },
    "certificate": {
        "answer": "Students can apply for certificates through the college office.",
        "source": "Certificate Information"
    }
}

@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    result = None

    if request.method == "POST":
        question = request.form.get("question", "").lower()

        for keyword, data in faq_data.items():
            if keyword in question:
                result = {
                    "answer": data["answer"],
                    "source": data["source"],
                    "mode": "faq"
                }
                break

        if result is None:
            result = {
                "answer": "Sorry, I could not find an answer. Please contact the college office.",
                "source": "General Info",
                "mode": "faq"
            }

    return render_template("index.html", question=question, result=result)

if __name__ == "__main__":
    app.run(debug=True)