from flask import Flask, request, render_template_string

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
            body {
                font-family: Arial, sans-serif;
                background-color: #f4f6f9;
                padding: 30px;
            }
            h1 {
                color: #2c3e50;
            }
            .card {
                background: white;
                padding: 15px;
                margin-bottom: 15px;
                border-radius: 10px;
                box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
            }
            a {
                text-decoration: none;
                color: #007bff;
            }
            .empty {
                color: gray;
            }
        </style>
    </head>
    <body>

        <h1> Social Saver Dashboard</h1>
        <hr>

        {% if links %}
            {% for link in links %}
                <div class="card">
                    <a href="{{ link }}" target="_blank">{{ link }}</a>
                </div>
            {% endfor %}
        {% else %}
            <p class="empty">No links saved yet.</p>
        {% endif %}

    </body>
    </html>
    """
    return render_template_string(template, links=saved_links)



@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    link = request.form.get("Body")

    if link:
        saved_links.append(link)

    return "Saved successfully!"



if __name__ == "__main__":
    app.run(port=5000, debug=True)