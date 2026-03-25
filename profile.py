from flask import Flask, render_template_string

app = Flask(__name__)

# ------------------ LINKS ------------------
GITHUB_URL = "https://github.com/Hariniguna2000/"
LINKEDIN = "https://www.linkedin.com/in/harini-gunasekaran-0147531aa/"
EMAIL = "harinigunasekaran24@gmail.com"

# ------------------ PROJECT DATA ------------------
projects = [
    {
        "title": "IMDB Analysis",
        "github": "https://github.com/Hariniguna2000/imdb-analysis",
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQBEu73_smKVQZgTWwx1o-7olezsx1-hihXvA&s",
        "desc": "Statistical analysis, regression & visualization"
    },
    {
        "title": "Adidas Sales",
        "github": "https://github.com/Hariniguna2000/adidas-sales-analytics",
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRxSyMJWSqLi2Q5hO2IzRFWdkBsoBWh47pZGw&s",
        "desc": "Forecasting, clustering & ML models"
    },
    {
        "title": "Tobacco Survey",
        "github": "https://github.com/Hariniguna2000/tobacco-survey-analysis",
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT-a7-6aqAbcnP1axKcCWNRcasIxd9Gkc10KA&s",
        "desc": "Power BI dashboards & demographic insights"
    },
    {
        "title": "Denied Claims",
        "github": "https://github.com/Hariniguna2000/denied-claims-analysis",
        "image": "data:image/jpeg;base64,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",
        "desc": "EDA, NLP & predictive modeling"
    }
]

# ------------------ MAIN TEMPLATE ------------------
html = """
<!DOCTYPE html>
<html>
<head>
<title>Portfolio</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap" rel="stylesheet">

<style>
body { margin:0; font-family:Poppins; background:linear-gradient(135deg,#0f172a,#1e293b); color:white; }
nav { display:flex; justify-content:space-between; padding:15px 40px; background:#020617; position:sticky; top:0; }
nav a { color:#38bdf8; margin:0 10px; text-decoration:none; }
nav a:hover { color:white; }
.hero { display:flex; justify-content:space-between; align-items:center; padding:80px 40px; flex-wrap:wrap; }
.hero-text { max-width:600px; }
.hero img { width:250px; border-radius:50%; box-shadow:0 10px 30px rgba(0,0,0,0.5); }
.hero h1 { font-size:3rem; }
.hero p { font-size:1.2rem; }
.section { padding:60px 20px; max-width:1100px; margin:auto; }
.grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:25px; }
.card { background:#1e293b; padding:20px; border-radius:15px; transition:0.3s; }
.card:hover { transform:scale(1.05); box-shadow:0 10px 25px rgba(56,189,248,0.3); }
img { width:100%; border-radius:10px; }
button { margin-top:10px; padding:10px; border:none; border-radius:20px; background:#38bdf8; cursor:pointer; }
.center { text-align:center; }
</style>
</head>

<body>

<nav>
<div><b>Harini</b></div>
<div>
<a href="#home">Home</a>
<a href="#about">About</a>
<a href="#projects">Projects</a>
<a href="#links">Links</a>
</div>
</nav>

<div class="hero" id="home">
<div class="hero-text">
<h1>Harini Gunasekaran</h1>
<p>Full Stack Developer | Data Analyst | AWS</p>
<p>{{ email }}</p>
</div>

<img src="https://media.licdn.com/dms/image/v2/D4E35AQH6U-NRhXcvnw/profile-framedphoto-shrink_400_400/B4EZ0isCdNIUAc-/0/1774403463253?e=1775008800&v=beta&t=NuPiPfv4iTzq7wihVwERYxTKaI0mFgmZBtc_h9UYqJ8" alt="Profile Photo">
</div>

<div class="section" id="about">
<h2>About Me</h2>
<div class="grid">
<div class="card">
<h3>Education</h3>
<p>St Clair College - Data Analytics</p>
<p>Madras University - BCA</p>
</div>
<div class="card">
<h3>Experience</h3>
<p>TCS - Full Stack Developer (3+ years)</p>
<p>Chennai, India</p>
</div>
<div class="card">
<h3>Skills</h3>
<p>Java, Angular, Python, SQL, AWS, ML</p>
</div>
<div class="card">
<h3>🎯 Areas of Interest</h3>
<p>🤖 NLP & Machine Learning</p>
<p>🧠 Artificial Intelligence</p>
<p>☁️ DevOps & Cloud</p>
<p>💻 Web Development</p>
</div>
</div>
</div>

<div class="section" id="projects">
<h2 class="center">Projects</h2>
<div class="grid">
{% for p in projects %}
<div class="card">
<img src="{{ p.image }}">
<h3>{{ p.title }}</h3>
<p>{{ p.desc }}</p>
<button onclick="window.open('{{ p.github }}')">View GitHub</button>
</div>
{% endfor %}
</div>
</div>

<div class="section center" id="links">
<h2>Websites & Links</h2>

<div class="card">
<h3>🔗 GitHub Profile</h3>
<p><a href="{{ github }}" target="_blank">{{ github }}</a></p>
</div>

<div class="card">
<h3>💼 LinkedIn Profile</h3>
<p><a href="{{ linkedin }}" target="_blank">{{ linkedin }}</a></p>
</div>



<div class="card">
<h3>📄 Resume</h3>
<p><a href="{{ linkedin }}" target="_blank">Download Resume</a></p>
</div>

</div>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html, projects=projects, email=EMAIL, linkedin=LINKEDIN, github=GITHUB_URL)

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
