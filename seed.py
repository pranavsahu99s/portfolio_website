import sys
from app import app, db, SiteContent, Skill, Experience, Project, Education

def seed_data(reset=False):
    with app.app_context():
        db.create_all()

        if reset:
            # Wipe content tables so an existing (e.g. production) database picks up the new seed
            for model in (SiteContent, Skill, Experience, Project, Education):
                model.query.delete()
            db.session.commit()
            print("Existing content cleared.")

        # Check if already seeded
        if Skill.query.first() is not None:
            print("Database already seeded.")
            return

        # Seed SiteContent
        site_content = SiteContent(
            hero_title="Hi, I'm Pranav Sahu",
            hero_subtitle="AI/ML Builder,Generative AI Engineer,Edge AI & Robotics,President @ RAIoT Labs",
            hero_description="I build AI that runs where it matters: Stable Diffusion on a 6 GB laptop GPU, a talking robot on an ESP32-S3, and data pipelines that turn raw financials into decisions.",
            about_text="Hi! I'm Pranav, a B.Tech Computer Science student at Amity University Rajasthan and President of RAIoT Labs, the university's Robotics, Automation & IoT lab of 25+ builders.\n\nMy core is AI: generative models, LLM-powered agents and edge inference. I like taking a model out of the notebook and making it work on real hardware, then measuring it. My local Stable Diffusion engine generates an image in 4.9 s on a 6 GB RTX 3050, 57% faster than the stock pipeline, and RIVA, the desk robot I co-built, holds hands-free voice conversations on dual-core FreeRTOS firmware.\n\nAt Bluestock Fintech I built an ETL pipeline and health-score dashboard for 92 Nifty 100 companies. I'm an Oracle Cloud Infrastructure 2025 AI Foundations Associate, represented the university at Pan IIT Rising 2025, and have competed in 7 national hackathons.\n\nWhen I'm not building, I'm ricing Arch Linux or mentoring juniors at the lab.",
            about_image_path="my_prof_pic.jpg",
            resume_file_path="Pranav_Sahu_Resume.pdf"
        )
        db.session.add(site_content)

        # Seed Education
        ed1 = Education(
            display_order=10,
            period="Aug 2024 - May 2028 (Expected)",
            degree="B.Tech in Computer Science and Engineering",
            institution="Amity University Rajasthan, Jaipur",
            description="GPA: 8.86/10. Coursework: Data Structures & Algorithms, Probability & Statistics, Python Programming, Computer Networks."
        )
        ed2 = Education(
            display_order=20,
            period="2021 - 2023",
            degree="Higher Secondary Education",
            institution="KPS Raipur",
            description="Completed my higher secondary education, scoring 89%, with a strong foundation in mathematics, physics, and computer science."
        )
        db.session.add_all([ed1, ed2])

        # Seed Skills
        skills = [
            ("Python", "code-2"),
            ("C / C++", "hash"),
            ("JavaScript", "file-json-2"),
            ("SQL", "database"),
            ("PyTorch", "flame"),
            ("Hugging Face & Diffusers", "sparkles"),
            ("LLMs, RAG & LoRA", "brain-circuit"),
            ("scikit-learn & XGBoost", "trending-up"),
            ("Edge AI (ESP32-S3, Raspberry Pi)", "cpu"),
            ("FreeRTOS", "timer"),
            ("pandas & NumPy", "table"),
            ("Streamlit & Plotly", "layout-dashboard"),
            ("AWS (EC2, S3)", "cloud"),
            ("Docker", "container"),
            ("FastAPI & Flask", "server"),
            ("React", "atom"),
            ("Linux", "terminal"),
            ("Git & GitHub", "git-branch")
        ]
        for name, icon in skills:
            db.session.add(Skill(name=name, icon_class=icon))

        # Seed Experiences
        exp1 = Experience(
            display_order=10,
            period="July 2026 - Present",
            title="President, RAIoT Labs",
            company="RAIoT Labs",
            description="Leading a 25+ member Robotics, Automation & IoT lab across 3 project tracks after serving as Student Coordinator (Oct 2025 - Jun 2026). Mentor juniors through weekly 1:1 reviews, organise campus events like Robo Race (150+ competitors) and hands-on AI, IoT and embedded workshops, and lead teams at national competitions with top-5 finishes in 2 events. Halved new-member onboarding (8 to 4 weeks) by documenting lab workflows.",
            image_path="raiot-logo.jpeg"
        )
        exp2 = Experience(
            display_order=20,
            period="June 2026 - August 2026",
            title="Data Analyst Intern, Bluestock Fintech",
            company="Bluestock Fintech",
            description="Built a Python ETL pipeline (pandas, SQLite) over up to 14 years of financial statements for 92 Nifty 100 companies. Engineered 5 financial ratios into a configurable 0-100 health score with A-D grades, and delivered a 5-page Streamlit + Plotly dashboard and Excel report backed by 32 pytest tests.",
            image_path="nifty100.jpg"
        )
        exp3 = Experience(
            display_order=30,
            period="March 2025",
            title="Cognizance IIT Roorkee",
            company="Cognizance",
            description="Team Leader for Line Follower competition, and Improvised the logic of the bot for better results. Helped the team in various other technical events and hackathons.",
            image_path="iitr.jpg"
        )
        exp4 = Experience(
            display_order=40,
            period="January 2025",
            title="Prometeo IIT Jodhpur",
            company="Prometeo",
            description="Led my team in Line Follower competition, Web-Hackathon and Capture-The-Flag event. Implemented embedded programming in various robotics events.",
            image_path="20250120_020853.jpg"
        )
        exp5 = Experience(
            display_order=50,
            period="November 2024",
            title="Sphinx MNIT",
            company="Sphinx",
            description="Participated in aero-modeling competition, and various other robotics events.",
            image_path="sphinx.jpg"
        )
        exp6 = Experience(
            display_order=60,
            period="Sept 2024 - Sept 2025",
            title="Developer, RAIoT Labs",
            company="RAIoT Labs",
            description="Joined as a Junior Developer and grew into a Senior Developer, building IoT and robotics projects with Arduino, ESP32 and embedded C++, from RFID attendance systems to competition line followers.",
            image_path="iitr_me2.jpg"
        )
        db.session.add_all([exp1, exp2, exp3, exp4, exp5, exp6])

        # Seed Projects
        p1 = Project(
            display_order=10,
            title="RIVA: Autonomous AI Desk Companion",
            description="An 8-DOF quadruped desk robot that roams with cliff and distance sensing and holds hands-free voice conversations. A Gemini persona returns JSON actions and ElevenLabs speech, streamed over WebSocket to dual-core FreeRTOS firmware with an interrupt-driven cliff reflex. Co-built with Ayush Kumar; 3rd of 15+ projects at Amity Innovation Day.",
            tags="ESP32-S3,FreeRTOS,C++,React Native,Gemini,ElevenLabs",
            image_path="riva.jpg",
            github_link="https://github.com/pranavsahu99s/riva-desk-companion",
            external_link="#"
        )
        p2 = Project(
            display_order=20,
            title="DreamStream: Local Stable Diffusion Engine",
            description="A hybrid local/cloud Stable Diffusion engine with FP16, DPM-Solver++ and hot-swappable LoRA adapters, streaming step-by-step progress to a React UI over WebSocket. 4.9 s per image on a 6 GB RTX 3050, 57% faster than the stock pipeline. 1st of 15+ entries at RAIoT Project Arena 2025.",
            tags="PyTorch,Diffusers,CUDA,FastAPI,React,WebSocket",
            image_path="dreamstream.jpg",
            github_link="https://github.com/pranavsahu99s/stable_diffusion_text2image",
            external_link="#"
        )
        p3 = Project(
            display_order=30,
            title="Nifty 100 Health Scorecard",
            description="Internship build at Bluestock Fintech: an ETL pipeline over 14 years of financial statements that scores 92 Nifty 100 companies 0-100 with A-D grades, explored through a 5-page Streamlit dashboard with a screener, sector comparison and per-company report cards.",
            tags="Python,pandas,SQLite,Streamlit,Plotly,pytest",
            image_path="nifty100.jpg",
            github_link="https://github.com/pranavsahu99s/nifty100-health-scorecard",
            external_link="#"
        )
        p4 = Project(
            display_order=40,
            title="SkillMetrics: Job-Fit Explorer",
            description="Pulls live openings from the RemoteOK and Arbeitnow APIs and scores each against a student's skills (JD-fit %) over a normalised SQL schema. Deployed on AWS EC2 behind nginx, with nightly SQLite backups to S3.",
            tags="Python,SQL,Streamlit,Plotly,AWS EC2,S3",
            image_path="skillmetrics.jpg",
            github_link="https://github.com/pranavsahu99s/skillmetrics",
            external_link="https://skillmetrics.pranavsahu.me"
        )
        p5 = Project(
            display_order=50,
            title="CropAdvisor",
            description="Crop recommendations for farmers from soil parameters and live seasonal weather (Open-Meteo), using a Naive Bayes model served by Flask and deployed serverless on Vercel with Turso.",
            tags="Flask,scikit-learn,Vercel,Turso",
            image_path=None,
            github_link="https://github.com/pranavsahu99s/ai-crop-recommendation-system",
            external_link="#"
        )
        p6 = Project(
            display_order=60,
            title="Attendance System",
            description="A full-featured IoT-based attendance solution that combines a physical check-in device with a powerful web-based backend. A person can clock in using an RFID card or a PIN on a numpad, with an LCD for instant feedback. The system features a Django web portal for administration and seamlessly syncs all attendance data in real-time directly to a Google Sheet, making record-keeping simple and accessible.",
            tags="ESP,Python,Django,Google Sheets API",
            image_path="rfid.jpeg",
            github_link="#",
            external_link="#"
        )
        p7 = Project(
            display_order=70,
            title="Line Follower Bot",
            description="An Arduino-based robot using a PID algorithm and an IR sensor array for ultra-smooth line following. It also implements a maze-solving algorithm to autonomously navigate complex intersections and paths. A TB6 motor driver provides precise motor control.",
            tags="Arduino,IOT,C++",
            image_path="line-follower.jpg",
            github_link="#",
            external_link="#"
        )
        p8 = Project(
            display_order=80,
            title="AI-Powered Portfolio",
            description="This site: a Flask portfolio with an admin dashboard where uploading a resume PDF lets Gemini extract skills and experience into the database automatically. Particle-animated frontend with Tailwind and vanilla JavaScript.",
            tags="Flask,Gemini,SQLAlchemy,Tailwind,JavaScript",
            image_path="Portfolio-Desenvolvedor-Web.webp",
            github_link="https://github.com/pranavsahu99s/portfolio_website",
            external_link="#"
        )
        db.session.add_all([p1, p2, p3, p4, p5, p6, p7, p8])

        db.session.commit()
        print("Database seeded successfully.")

if __name__ == "__main__":
    seed_data(reset="--reset" in sys.argv)
