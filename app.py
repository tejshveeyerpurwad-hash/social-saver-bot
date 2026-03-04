from flask import Flask, request, render_template_string, redirect

app = Flask(__name__)


saved_links = []

@app.route("/")
def home():
    template = """
<!DOCTYPE html>
<html>
<head>
<title>Social Saver Dashboard</title>

<style>
body{
    font-family: Arial;
    background:#f4f6f9;
    padding:30px;
}

h1{
    color:#2c3e50;
}

.stats{
    background:white;
    padding:15px;
    border-radius:10px;
    margin-bottom:20px;
    box-shadow:0 4px 10px rgba(0,0,0,0.1);
}

.card{
    background:white;
    padding:15px;
    margin-bottom:15px;
    border-radius:10px;
    box-shadow:0 4px 10px rgba(0,0,0,0.1);
    display:flex;
    justify-content:space-between;
    align-items:center;
}

a{
    color:#007bff;
    text-decoration:none;
}

input{
    padding:10px;
    width:350px;
}

button{
    padding:10px 15px;
    background:#007bff;
    color:white;
    border:none;
    border-radius:5px;
}

.delete{
    background:#ff4d4d;
}

</style>
</head>

<body>

<h1>Social Saver Dashboard</h1>

<div class="stats">
Total Links Saved: <b>{{ links|length }}</b>
</div>

<form action="/add" method="POST">
<input type="text" name="link" placeholder="Paste link here..." required>
<button type="submit">Save Link</button>
</form>

<hr>

{% if links %}
{% for link in links %}
<div class="card">

<a href="{{link}}" target="_blank">{{link}}</a>

<form action="/delete/{{loop.index0}}" method="POST">
<button class="delete">Delete</button>
</form>

</div>
{% endfor %}
{% else %}
<p>No links saved yet.</p>
{% endif %}

</body>
</html>
"""
    return render_template_string(template, links=saved_links)



@app.route("/add", methods=["POST"])
def add():
    link = request.form.get("link")

    if link:
        saved_links.append(link)

    return redirect("/")



@app.route("/delete/<int:index>", methods=["POST"])
def delete(index):
    saved_links.pop(index)
    return redirect("/")



@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    link = request.form.get("Body")

    if link:
        saved_links.append(link)

    return "Saved successfully!"


if __name__ == "__main__":
    app.run(port=5000, debug=True)