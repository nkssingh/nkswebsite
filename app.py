from flask import Flask, render_template, request  # Import Flask framework, template rendering, and request handling

app = Flask(__name__)  # Create the Flask application object, using current module name for resource lookup

# Home / Index
@app.route("/")  # Define route for the root URL "/"
def index():  # Function to handle requests to "/"
    return render_template("index.html")  # Render and return the index.html template

# Offerings
@app.route("/offerings")  # Define route for "/offerings"
def offerings():  # Function to handle requests to "/offerings"
    return render_template("offerings.html")  # Render and return offerings.html

# Products
@app.route("/products")  # Define route for "/products"
def products():  # Function to handle requests to "/products"
    return render_template("products.html")  # Render and return products.html

# Services
@app.route("/services")  # Define route for "/services"
def services():  # Function to handle requests to "/services"
    return render_template("services.html")  # Render and return services.html

# Use Cases
@app.route("/use-cases")  # Define route for "/use-cases"
def use_cases():  # Function to handle requests to "/use-cases"
    return render_template("use-cases.html")  # Render and return use-cases.html

# Case Studies
@app.route("/case-studies")  # Define route for "/case-studies"
def case_studies():  # Function to handle requests to "/case-studies"
    return render_template("case-studies.html")  # Render and return case-studies.html

# About Us
@app.route("/about-us")  # Define route for "/about-us"
def about_us():  # Function to handle requests to "/about-us"
    return render_template("about-us.html")  # Render and return about-us.html

# Contact Us (simple page)
@app.route("/contact-us")  # Define route for "/contact-us"
def contact_us():  # Function to handle requests to "/contact-us"
    return render_template("contact-us.html")  # Render and return contact-us.html

# Contact (GET + POST for form handling)
@app.route("/contact", methods=["GET", "POST"])  # Define route for "/contact" with GET and POST methods
def contact():  # Function to handle requests to "/contact"
    if request.method == "POST":  # Check if the request is a POST (form submission)
        name = request.form.get("name")  # Get 'name' field from submitted form
        email = request.form.get("email")  # Get 'email' field from submitted form
        message = request.form.get("message")  # Get 'message' field from submitted form
        # TODO: handle form submission (save to DB, send email, etc.)  # Placeholder for actual form handling logic
        print(f"New message from {name} ({email}): {message}")  # Print submitted data to console (for debugging)
        # You can flash a success message or redirect here  # Suggestion for user feedback after submission
    return render_template("contact-us.html")  # Render and return contact.html (form page)

if __name__ == "__main__":  # Ensure this code runs only when executed directly (not imported as a module)
    app.run(debug=True)  # Start the Flask development server with debug mode enabled
