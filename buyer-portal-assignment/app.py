from flask import Flask, render_template
from auth import auth_bp
from favourites import fav_bp
from models import create_tables

app = Flask(__name__)

# Create DB tables
create_tables()

# Register routes
app.register_blueprint(auth_bp)
app.register_blueprint(fav_bp)

# Login page
@app.route("/")
def home():
    return render_template("login.html")

# Dashboard page
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

# Register page
@app.route("/register-page")
def register_page():
    return render_template("register.html")


# Run app
if __name__ == "__main__":
    app.run(debug=True)