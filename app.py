from flask import Flask
import webbrowser
from threading import Timer
import os

app = Flask(__name__)

# HTML template function
def render_page(title, content, links=None, projects=None, img_url=None):
    # Links section (Home, About, Contact, etc.)
    links_html = ""
    if links:
        links_html = "<ul>" + "".join(f"<li>{link}</li>" for link in links) + "</ul>"

    # Projects section
    projects_html = ""
    if projects:
        projects_html += '<div style="display:flex; flex-wrap:wrap; gap:15px;">'
        for p in projects:
            projects_html += f'''
            <div class="project-card">
                <h3>{p['name']}</h3>
                <img src="{p['img']}" alt="{p['name']}">
                <p>{p['desc']}</p>
                <a href="{p['link']}"><button>View Project</button></a>
            </div>
            '''
        projects_html += '</div>'

    # Image section
    img_html = f'<img src="{img_url}" alt="{title}" style="max-width:300px; display:block; margin-bottom:20px;">' if img_url else ""

    return f"""
    <html>
    <head>
        <title>{title}</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 50px;
                background-color: #f2f2f2;
            }}
            h1 {{ color: #333; }}
            .nav a {{
                margin-right: 15px;
                text-decoration: none;
                color: #007BFF;
            }}
            .nav a:hover {{ text-decoration: underline; }}
            .nav {{ margin-bottom: 20px; }}
            .content {{
                background-color: white;
                padding: 20px;
                border-radius: 10px;
                box-shadow: 0 0 10px rgba(0,0,0,0.1);
            }}
            .project-card {{
                border: 1px solid #ccc;
                border-radius: 10px;
                padding: 15px;
                width: 250px;
                background-color: #fff;
            }}
            .project-card img {{ width: 100%; border-radius: 5px; }}
            button {{
                padding: 10px 15px;
                background-color: #007BFF;
                color: white;
                border: none;
                border-radius: 5px;
                cursor: pointer;
                margin-top: 10px;
            }}
            button:hover {{ background-color: #0056b3; }}
            ul {{ list-style: none; padding-left: 0; }}
            li {{ margin-bottom: 10px; }}
        </style>
    </head>
    <body>
        <div class="nav">
            <a href="/">Home</a>
            <a href="/about">About</a>
            <a href="/projects">Projects</a>
            <a href="/contact">Contact</a>
        </div>
        <div class="content">
            <h1>{title}</h1>
            {img_html}
            <p>{content}</p>
            {links_html}
            {projects_html}
        </div>
    </body>
    </html>
    """

# Home page
@app.route("/")
def home():
    links = [
        '<a href="/projects">Explore My Projects</a>',
        '<a href="/contact">Contact Me</a>'
    ]
    return render_page(
        "Home",
        "Welcome to my personal portfolio! Here you can see my projects and get in touch with me.",
        links=links,
        img_url="/static/home.jpg"
    )

# About page
@app.route("/about")
def about():
    links = ['<a href="/projects">Check my projects</a>']
    return render_page(
        "About",
        "Hi! I am Galgalo Godana, a Python developer creating web applications using Flask. I enjoy learning new technologies and building useful applications.",
        links=links,
        img_url="/static/about.jpg"
    )

# Projects page
@app.route("/projects")
def projects():
    projects_list = [
        {"name": "Flask Blog", "img": "/static/project1.jpg", "desc": "A blog app built with Flask to share articles.", "link": "/"},
        {"name": "Portfolio Website", "img": "/static/project2.jpg", "desc": "My personal portfolio website showcasing my projects.", "link": "/"},
        {"name": "ToDo App", "img": "/static/project3.jpg", "desc": "A simple task manager to organize daily tasks.", "link": "/"}
    ]
    return render_page(
        "Projects",
        "Here are some of my projects. Click 'View Project' to explore each one.",
        projects=projects_list
    )

# Contact page
@app.route("/contact")
def contact():
    links = [
 	'<a href="https://mail.google.com/mail/?view=cm&fs=1&to=ggalgalo062@gmail.com" target="_blank">📧 Email Me</a>',
        '<a href="tel:+251941546632">📞 Call Me</a>',
        '<a href="https://github.com/galgalogodana885-star" target="_blank">🐱 GitHub</a>'
    ]
    return render_page(
        "Contact",
        "You can reach me using the links below or visit my GitHub profile for my projects:",
        links=links
    )

if __name__ == "__main__":
    if os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        Timer(1, lambda: webbrowser.open("http://127.0.0.1:5000")).start()
    app.run(debug=True)
