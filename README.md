# EasyPermit – Smart Industrial Approval & Compliance Platform
## Project Overview

EasyPermit is a web-based platform designed to streamline industrial approval processes and simplify access to government services. It provides a unified digital platform for businesses to register, submit applications, upload required documents, track department-wise approval statuses, and manage compliance requirements.

The system aims to reduce administrative delays, minimise repetitive paperwork, and improve transparency by coordinating multiple departmental approval workflows through a single platform.

## Objective

- Simplify industrial approval and licensing procedures through a unified platform.
- Reduce incomplete applications and repeated document submissions.
- Generate customised approval and document checklists based on industry details.
- Enable businesses to track application progress using a unique Application ID.
- Facilitate parallel review and approval workflows across multiple departments.
- Improve transparency through centralised application and compliance tracking.
- Simplify compliance management and renewal tracking.

## Key Features

- Business registration and applicant login.
- Automatic Application ID generation.
- Industry-based approval and document checklist.
- Centralised document upload and management.
- Department-wise application review and status tracking.
- Officer portal for approval, rejection, and requesting additional information.
- Compliance and renewal reminder management.
- In-app application status notifications.

## Technologies Used

- Python
- Streamlit
- HTML
- MySQL
- MySQL Connector for Python

## Prerequisites

- Python 3.x
- MySQL Server
- MySQL Workbench
- Streamlit
- MySQL Connector for Python
- Code Editor (Visual Studio Code / PyCharm)

## How to Run the Project

1. Clone or download the project repository.
2. Install Python and MySQL Server.
3. Install the required Python libraries:

   `pip install streamlit mysql-connector-python`

4. Open MySQL Workbench and execute the `database.sql` file to create the required database and tables.
5. Configure your MySQL username and password in the `DB_CONFIG` section of `app.py`.
6. Open the project folder in the terminal.
7. Run the application using:

   `streamlit run app.py`

8. Open the local URL displayed in the terminal to access the application.

## Demo Officer Login

- **Email:** `officer@scope.demo`
- **Password:** `Officer@123`

## Problem Statement Details

- **Hackathon:** Smart India Hackathon 2026
- **Problem Statement ID:** SIH26130
- **Theme:** Smart Automation
- **Team Name:** Tech Prodigy
- **Team ID:** 174770

## Developed By

**Student Name:** Nishitha S  
**Department:** Information Technology  
**College:** KPR Institute of Engineering and Technology

## Future Enhancements

- Integration with government approval portals.
- SMS and email notifications for application updates.
- Automated Master Industry Clearance Certificate generation.
- Advanced approval analytics and processing-time prediction.
- Expanded departmental services and compliance management.

**Note:** EasyPermit is a partial prototype developed for Smart India Hackathon 2026. Certain advanced functionalities are planned for future development.
