# VisionAttend

**AI-Powered Student Attendance System using Face Recognition and Computer Vision.**

VisionAttend is a student attendance management project designed to help university instructors manage attendance using facial recognition.

The planned workflow allows an instructor to capture a group photo, transfer it to a computer, and use the system to identify enrolled students and assist with attendance recording.

## Project Status

The project is currently under development.

The current implementation focuses on the foundational backend, database structure, and student enrollment functionality.

## Current Features

- SQLite database integration.
- Student registration using a unique student code.
- Student lookup by university code.
- Database tables for students and face embeddings.
- Database tables for attendance sessions and attendance records.
- Initial database and enrollment tests.
- Centralized project configuration.

## Planned Features

- Face detection and recognition from group photos.
- Student face enrollment.
- Attendance session management.
- Attendance review and confirmation.
- Attendance reports and export.
- User-friendly graphical interface.

## Technology Stack

- Python
- OpenCV
- InsightFace
- ONNX Runtime
- SQLite
- NumPy

## Project Structure

```text
VisionAttend/
│
├── attendance/       # Attendance management
├── config/           # Project configuration
│   └── settings.py
├── data/             # Local student and attendance data
├── database/         # Database management
│   └── db_manager.py
├── enrollment/       # Student enrollment
│   └── student_enrollment.py
├── models/           # Face recognition models
├── recognition/      # Face recognition components
├── tests/            # Project tests
├── ui/                # User interface
│
├── test_database.py
├── test_enrollment.py
├── .gitignore
└── README.md
```

## Database Design

The current SQLite database contains four main tables:

| Table | Purpose |
|---|---|
| `students` | Stores student information |
| `face_embeddings` | Stores numerical face representations |
| `attendance_sessions` | Stores attendance session details |
| `attendance_records` | Stores student attendance results |

## Getting Started

### Requirements

- Python 3.12
- Git
- Required Python libraries for the project

### Setup

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd VisionAttend
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies after reviewing the project's dependency list.

## Privacy

Student photos, local databases, face embeddings, and other personal attendance data are excluded from the public repository.

Do not upload real student data or private biometric information.

## Development Approach

VisionAttend is being developed incrementally, starting with database management and student enrollment before integrating the complete face recognition and attendance workflow.

## License

No license has been added yet.
