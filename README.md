# 🎓 Intelligent AI Attendance System

An AI-powered attendance management system designed to simplify classroom attendance using facial recognition and automated attendance tracking. The application combines computer vision, machine learning, and a cloud database to support digital attendance workflows.

## ✨ Features

* **AI-Based Face Recognition** — Identify registered students using facial recognition.
* **Automated Attendance** — Support attendance marking through the face-recognition pipeline.
* **Teacher Dashboard** — Provide a dedicated interface for teacher authentication and attendance management.
* **Student Management** — Organize student-related information for attendance workflows.
* **Subject Management** — Retrieve and manage teacher-associated subjects.
* **Attendance Records** — Access stored attendance information through the database integration.
* **Cloud Database Integration** — Use Supabase to store and retrieve application data.
* **Interactive Web Interface** — Navigate attendance workflows through a Streamlit application.

## 🛠️ Tech Stack

| Category             | Technologies                                                                       |
| -------------------- | ---------------------------------------------------------------------------------- |
| Programming Language | Python                                                                             |
| Frontend / UI        | Streamlit                                                                          |
| Computer Vision      | Face Recognition, dlib-based components                                            |
| Machine Learning     | Scikit-learn, Support Vector Classifier (SVC)                                      |
| Database             | Supabase, PostgreSQL                                                               |
| Image Processing     | NumPy and supporting image-processing libraries, as required by the implementation |
| Version Control      | Git, GitHub                                                                        |

## 🧠 How It Works

1. **Teacher Authentication:** Teachers access the application through the authentication workflow.
2. **Student Data Management:** Registered student information is used by the attendance system.
3. **Face Processing:** The facial recognition pipeline processes input images and extracts facial information.
4. **Student Identification:** The trained classification component helps identify a registered student.
5. **Attendance Management:** The application uses the recognition result in its attendance workflow.
6. **Database Operations:** Supabase handles supported data retrieval and storage operations.
7. **Attendance Review:** Teachers can access attendance information through the application interface.

## 📂 Project Structure

```text
Intelligent-AI-Attendance-System/
│
├── app.py
├── requirements.txt
│
├── src/
│   ├── database/
│   │   ├── config.py
│   │   └── db.py
│   │
│   ├── pipelines/
│   │   └── face_pipeline.py
│   │
│   ├── screens/
│   │   └── teacher_screen.py
│   │
│   └── ...
│
├── .streamlit/
│   └── secrets.toml
│
└── README.md
```

*Note: This is a representative structure based on the known modules. Keep only the files and folders that exist in your repository.*

## ⚙️ Installation and Setup

### Prerequisites

* Python installed on your system
* Git
* A Supabase project with the required database tables configured
* A working camera or compatible image input for the face-recognition workflow

### 1. Clone the Repository

```bash
git clone https://github.com/pushpank-singh1/Intelligent-AI-Attendance-System.git
cd Intelligent-AI-Attendance-System
```

### 2. Install Dependencies

Install the project dependencies using the existing Python environment:

```bash
python -m pip install -r requirements.txt
```

**Important:** Facial recognition libraries can require compatible native dependencies. Follow the installation requirements for the versions specified by your project.

### 3. Configure Supabase

Create a Supabase project and obtain its project URL and API key from the project settings.

Create a `.streamlit/secrets.toml` file if your application uses Streamlit secrets:

```toml
SUPABASE_URL = "your-supabase-project-url"
SUPABASE_KEY = "your-supabase-api-key"
```

Use the appropriate key type and permissions for your application. Never commit secret keys or privileged database credentials to GitHub.

Ensure that the key names match those referenced in `src/database/config.py`.

### 4. Run the Application

From the project root, execute:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal to access the application.

## 🔐 Security Considerations

* Keep Supabase credentials outside publicly accessible source code.
* Apply appropriate database access policies and permissions.
* Restrict access to teacher and attendance-management functions.
* Handle student facial data responsibly and obtain appropriate consent.
* Avoid storing unnecessary biometric information.
* Validate recognition results before relying on them for consequential attendance decisions.

## 🚀 Future Enhancements

Potential improvements include:

* Enhanced facial recognition under different lighting conditions.
* Liveness detection to reduce photo-based spoofing.
* Improved recognition evaluation using precision, recall, and false-acceptance rates.
* Attendance analytics and downloadable reports.
* More comprehensive role-based access controls.
* Automated testing and deployment workflows.

These are potential extensions, not claims about currently implemented functionality.

## 🎯 Project Objective

The objective of the Intelligent AI Attendance System is to explore how artificial intelligence and computer vision can streamline attendance management, reduce manual effort, and provide a more convenient digital workflow for educational environments.

## 👨‍💻 Author

**Pushpank Singh**

* GitHub: [pushpank-singh1](https://github.com/pushpank-singh1)
* LinkedIn: [Pushpank Singh](https://www.linkedin.com/in/pushpanksingh/)

---

*This project is intended for educational and development purposes. Recognition performance depends on the quality of the input data, model configuration, and operating conditions.*
