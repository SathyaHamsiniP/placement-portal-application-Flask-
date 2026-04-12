# Placement Coordination System (Flask Implementation)

## Project Motivation

Campus recruitment workflows involve multiple approval layers, eligibility filtering, and structured communication between students and recruiters. This project implements a lightweight placement coordination system that models these interactions through role-specific dashboards and controlled application pipelines.

The system was designed to simulate a simplified recruiter-side applicant tracking workflow rather than a basic job-posting portal.

---

## Architectural Approach

The application follows a modular Blueprint-based structure separating responsibilities into four independent components:

* authentication controller
* administrator supervision panel
* recruiter workspace
* student interaction portal

This separation allows each role to operate independently while sharing a consistent database layer.

---

## Recruiter Workflow Modeling

Recruiter access is restricted until administrator verification is completed. Once approved, recruiters can create placement drives and monitor applicant movement through multiple hiring stages.

Implemented recruiter-side tracking includes:

* placement-drive lifecycle management
* job visibility control (open / closed switching)
* applicant stage transitions across evaluation rounds
* non-destructive job rejection visibility (viewing reasons for disapproval)
* branch-wise applicant distribution analysis
* aggregated hiring statistics (including active and rejected drives)

These analytics allow recruiters to evaluate response quality instead of only counting applications.

---

## Eligibility-Based Job Visibility Logic

Unlike simple listing systems, placement drives are filtered before being displayed to students. Only drives meeting academic thresholds are shown.

Eligibility enforcement is implemented using:

* minimum CGPA filtering
* administrator approval validation
* job activity status verification

This prevents students from applying to roles outside eligibility criteria.

---

## Application Lifecycle Tracking

Applications move through recruiter-controlled evaluation stages instead of remaining static submissions.

Supported transitions include:

* submission stage
* review stage
* interview stage
* offer stage
* acceptance stage

Each transition updates stored application state for dashboard analytics.

---
## One Student - One Placement Policy

Students once placed in a company, cannot apply for any other placement Drives.
Placed student records are not visible to any company, except for the company they are placed in.

* job application buttons disabled
* placed student records are visible only to the company they are placed in - in the respective company's shortlisted list

## Resume Storage Strategy

Students upload resumes during registration and may replace them later from their profile workspace.

Uploaded files are:

* sanitized before storage
* uniquely renamed using email-based prefixes
* stored outside template directories
* referenced through database path tracking

This ensures safe reuse during recruiter review.

---

## Administrator Oversight Capabilities

The administrator panel acts as a moderation layer between recruiters and students.

Administrative controls include:

* recruiter verification before activation
* non-destructive placement-drive rejection (preserving data for recruiter feedback)
* automated UI locking for rejected recruitment drives
* searchable and editable student directory
* searchable and editable recruiter directory
* platform-wide activity summaries
* account deactivation and deletion support

This prevents unverified placement drives from appearing in the student interface.

---

## Duplicate Application Prevention Strategy

To maintain realistic placement workflows, repeated submissions to the same drive are restricted.

This constraint is enforced through:

* database-level uniqueness checks
* runtime validation before insertion

Students therefore interact with each placement drive only once.

---

## Recruiter Dashboard Insights

Instead of static counts, recruiter dashboards expose response-quality indicators such as:

* number of drives awaiting approval
* total applicants per recruiter
* pending evaluation workload
* historical role analytics (including rejected and closed drives)
* peak placement season
* progression counts across evaluation stages

These metrics help simulate decision-support behavior seen in real hiring dashboards.

---

## Data Model Relationships

Core entities participating in placement coordination:

* Administrator account
* Recruiter organizations
* Student academic profiles
* Placement drives
* Application progression records
* Final placement confirmations

Relationships enforce structured mapping between drives, applicants, and recruiter ownership.

---


## Technology Choices

Backend services:

Flask with Blueprint modularization
SQLAlchemy ORM relational modeling
SQLite for lightweight deployment

Frontend rendering:

Jinja template engine
Bootstrap layout utilities

---

## Local Execution Workflow (For Users)

1. **Create & Activate Environment**:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Build Database Schema**: 
   (Since the migration folder is provided, you only need to apply it)
   ```bash
   flask db upgrade
   ```

4. **Seed Demo Data**:
   (Populates 10+ Companies, 20+ Students, and various Job Drives)
   ```bash
   python seeding.py
   ```

5. **Run Server**:
   ```bash
   flask run
   ```

---

## Demo Login Credentials

| Role | Email | Password |
| :--- | :--- | :--- |
| **Admin** | admin@placement.com | admin123 |
| **Company** | company1@demo.com | Demo123 |
| **Student** | student1@demo.com | Demo123 |

*(Refer to seeding.py for more demo accounts)*

## Implementation Notes

This system emphasizes workflow correctness over interface complexity. The focus of development was:

* enforcing eligibility before application
* maintaining recruiter approval pipelines
* tracking application-stage transitions
* supporting structured recruiter analytics
* preventing duplicate submissions
* restricting further applications or selections after placement confirmation

These behaviors together approximate a simplified campus recruitment coordination environment.
