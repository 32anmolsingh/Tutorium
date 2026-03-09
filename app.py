from flask import Flask, render_template, request, url_for
from openai import *
from datamanagment import *
import json
import base64
app = Flask(__name__)
client = OpenAI()
#client = OpenAI()
#response = client.chat.completions.create(model="gpt-4o", messages=[
   #     {"role": "system",
  #       "content": "You are a coder teacher."},
    #    {"role": "user", "content":"How to use print statement in python teacher?"}
 #   ])
#print(response)
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/login', methods=['POST'])
def login():
    return render_template('login.html')

@app.route('/signup', methods=['POST'])
def signup():
    return render_template('signup.html')

@app.route('/homelogin', methods=['POST'])
def homelogin():
    username = request.form.get('username')
    password = request.form.get('password')
    print(username)
    data = get_data(username)
    if not data:
        print("Aaron sabatoged the systems")
        return render_template("failure.html")
    if data[1] == str(password):
        return render_template('home.html')
    return render_template("failure.html")

@app.route('/homesignup', methods=["POST"])
def homesignup():
    addUser(request.form.get('username'), request.form.get('password'))
    return render_template("home.html")

import base64

@app.route('/results', methods=["POST"])
def results():

    file = request.files['homework']

    if file.filename == "":
        return "No file uploaded"

    # read image bytes
    image_bytes = file.read()

    # convert to base64 string
    base64_image = base64.b64encode(image_bytes).decode("utf-8")

    response = client.chat.completions.create(
        model="gpt-4o",
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a homework evaluator. Analyze the homework image. "
                    "Return JSON where keys are question numbers and values contain "
                    "'correct_answer' and 'student_mistake' Explain deeply and thouraly; for student mistake."
                )
            },
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Grade this homework."},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{base64_image}"
                        }
                    }
                ]
            }
        ]
    )

    content = response.choices[0].message.content
    results = json.loads(content)

    return render_template("results.html", results=results)
app.run()