from flask import Flask, render_template


PORTFOLIO = {
    "name": "Vikram Arunkumar",
    "title": "Software engineer, data scientist, and security-minded builder.",
    "intro": (
        "I build software and data solutions across engineering, machine learning, "
        "automation, and cybersecurity."
    ),
    "email": "vikram.arunkumar1119@gmail.com",
    "phone": "908-670-2211",
    "linkedin_url": "https://www.linkedin.com/in/sdlc-software-engineer/",
    "projects": [
        {
            "number": "01",
            "title": "AI chatbot interface",
            "description": (
                "Helped create a client-side interface that let users submit questions "
                "and receive responses from an AI bot."
            ),
            "tags": "Frontend · AI systems · Testing",
        },
        {
            "number": "02",
            "title": "Radar software automation",
            "description": (
                "Developed C++ and Linux software for radar systems, including process "
                "automation and radar power resource management."
            ),
            "tags": "C++ · Linux · Jenkins",
        },
        {
            "number": "03",
            "title": "Large-scale data integration",
            "description": (
                "Supported projects that standardized and integrated more than 5.5B "
                "yearly transactions for analysis and business intelligence."
            ),
            "tags": "Hadoop · R · SQL · QlikView",
        },
    ],
    "experience": [
        {
            "role": "Area E4 Director",
            "company": "Toastmasters International",
            "location": "Santa Clara, CA",
            "date": "July 2026 - June 2027",
            "details": [
                "Helped Clubs focus on their educational goals.",
                "Helped the Area to maintain continuity.",
                "Ensured no club was left behind in their progress.",
            ],
        },

        {
            "role": "President of Fair Oaks Toastmasters Club",
            "company": "Fair Oaks Toastmasters @ Toastmasters International",
            "location": "Santa Clara, CA",
            "date": "July 2026 - June 2027",
            "details": [
                "Managed the club's operations and events.",
                "Structured clear responsibilities for club officers.",
                "Created a clear leadership organization chart for different officer teams to fulfill their responsibilities"
            ],
        },

        {
            "role": "Area E3 Director",
            "company": "Toastmasters International",
            "location": "Santa Clara, CA",
            "date": "July 2025 - June 2026",
            "details": [
                "Helped Clubs focus on their educational goals.",
                "Helped the Area to maintain continuity.",
                "Ensured no club was left behind in their progress.",
            ],
        },

        {
            "role": "VP Education of Fair Oaks Toastmasters Club",
            "company": "Fair Oaks Toastmasters Club @ Toastmasters International",
            "location": "Santa Clara, CA",
            "date": "July 2025 - June 2026",
            "details": [
                "Helped the club focus on their educational goals.",
                "Helped the club maintain continuity.",
                "Ensured no member was left behind in their progress.",
                "Helped members achieve their educational goals.",
            ],
        },
        
        {
            "role": "VP Public Relations of Fair Oaks Toastmasters Club",
            "company": "Fair Oaks Toastmasters Club @ Toastmasters International",
            "location": "Santa Clara, CA",
            "date": "July 2024 - June 2025",
            "details": [
                "Helped the club publish events on the website and social media links.",
                "Maintained LinkedIn profile and company page.",
                "Created and managed social media content on Instagram.",
                "Posted flyers in library and community centers for club events.",
            ],
        },

        {
            "role": "Data Scientist Intern (Contract)",
            "company": "Customer Insights",
            "location": "Sunnyvale, CA",
            "date": "July 2024",
            "details": [
                "Produced viable datasets with Automate Systems.",
                "Helped create and test a client-side AI chatbot interface.",
                "Helped design an application using Figma design patterns.",
            ],
        },
        {
            "role": "Cybersecurity Intern",
            "company": "Help Us Grow Reading Program",
            "location": "San Jose, CA",
            "date": "July 2024",
            "details": [
                "Created standard operating procedures for cybersecurity practices.",
                "Performed operating-system risk assessments and mitigations.",
                "Updated cloud-storage security and cybersecurity documentation.",
            ],
        },
        {
            "role": "Software Engineer (Contract)",
            "company": "Bank of New York Mellon Pershing",
            "location": "Jersey City, NJ",
            "date": "September 2021",
            "details": [
                "Wrote Java programs for the Cost Basis Program and automated downstream processing.",
                "Executed Oracle and SQL jobs for account, security, position, and activity data.",
                "Created Alteryx, Jaspersoft, and Tableau workflows for budget analysis and reporting.",
            ],
        },
        {
            "role": "Software Engineer",
            "company": "Raytheon Technologies",
            "location": "Marlborough, MA",
            "date": "June 2019",
            "details": [
                "Developed C++ and Linux software for the Radar Software Product Line and Integrated Defense Systems.",
                "Automated processes, managed radar power resources, and retired legacy software.",
                "Implemented, tested, debugged, and fixed software through Jenkins and Scrum workflows.",
            ],
        },
        {
            "role": "Intern",
            "company": "Symphony Health",
            "location": "Conshohocken, PA",
            "date": "May 2018",
            "details": [
                "Used Hadoop, SharePoint, R, and SQL for data integration, storage, and analysis.",
                "Supported business intelligence dashboards with QlikView and QlikSense.",
                "Worked with billions of records, including HIPAA-compliant healthcare data.",
            ],
        },
    ],
    "education": [
        {
            "degree": "Master of Science, Engineering",
            "school": "San Jose State University",
            "location": "San Jose, CA",
            "date": "2023 - 2026",
        },
        {
            "degree": "Bachelor of Science, Computer Engineering (Honors)",
            "school": "Stevens Institute of Technology",
            "location": "Hoboken, NJ",
            "date": "2015 - 2019",
        },
    ],
    "certifications": [
        "UiPath RPA Developer Foundation",
        "Statistical Analysis System (SAS)",
        "Cisco Networking Academy: Introduction to Cybersecurity",
        "AI Security & Governance",
        "Secret Security Clearance, U.S. Department of Defense",
    ],
    "skills": {
        "Languages and data": "Java · C++ · Python · R · Hadoop · SQL · SAS · UNIX · Matillion ETL",
        "Tools and practices": "Tableau · AWS · Machine Learning · Database Management · RPA · Cloud Computing · SDLC",
    },
}


def create_app() -> Flask:
    """Create and configure the portfolio application."""
    app = Flask(__name__)

    @app.get("/")
    def home() -> str:
        return render_template("index.html", portfolio=PORTFOLIO)

    return app


app = create_app()


if __name__ == "__main__":
    app.run()
