# Overview

This Software Requirements Specification (SRS) serves as the authoritative reference for the Library Study Room Reservation System. It defines the system's functional and non-functional requirements, outlines the change management plan for workplace adoption, establishes traceability between requirements and finalized UML design artifacts, and links to all software artifacts produced throughout the project.

# Software Requirements

This section specifies the Functional Requirements (FR) and Non-Functional Requirements (NFR) of the Library Study Room Reservation System. Requirements are organized into five functional categories and five non-functional categories, with each requirement assigned a unique identifier for traceability.

## Functional Requirements

### Account Management

| ID | Requirement |
| :--- | :--- |
| FR1 | The system shall allow users to create an account. |
| FR2 | The system shall assign the student role to newly registered general users by default. |
| FR3 | The system shall associate all created reservations with the authenticated user's account. |
| FR4 | The system shall allow authenticated users to log out of their account. |
| FR5 | The system shall restrict users to viewing only their own upcoming reservations. |

### Book a Room Page

| ID | Requirement |
| :--- | :--- |
| FR6 | The system shall allow users to select a reservation duration from the allowed duration options. |
| FR7 | The system shall allow users to select future dates to view available study rooms. |
| FR8 | The system shall generate a unique identifier for each reservation. |
| FR9 | The system shall allow users to select an available start time for their chosen room, date, and duration. |
| FR10 | The system shall hide or disable rooms and time slots that are unavailable for reservation. |

### View Reservations Page

| ID | Requirement |
| :--- | :--- |
| FR11 | The system shall allow users to view all of their active upcoming reservations. |
| FR12 | The system shall display key reservation details, including room name, date, start time, end time, and status. |
| FR13 | The system shall allow users to initiate the cancellation of an active reservation. |
| FR14 | The system shall prompt users to confirm a cancellation before updating the reservation status. |
| FR15 | The system shall keep the existing reservation active if the user declines the cancellation confirmation prompt. |

### Reservation History Page

| ID | Requirement |
| :--- | :--- |
| FR16 | The system shall allow users to view their canceled reservations. |
| FR17 | The system shall display key details for each historical reservation, including room name, date, start time, end time, and status. |
| FR18 | The system shall display the exact date and time a reservation was canceled. |
| FR19 | The system shall allow users to view their past completed reservations in addition to canceled reservations. |
| FR20 | The system shall display reservation history entries in chronological order so users can easily locate past and canceled bookings. |

### Calendar Page

| ID | Requirement |
| :--- | :--- |
| FR21 | The system shall display the user's active reservations within the calendar view. |
| FR22 | The system shall allow users to navigate between different months on the calendar. |
| FR23 | The system shall visually highlight the current date on the calendar. |
| FR24 | The system shall provide a control to navigate directly back to the current date on the calendar. |
| FR25 | The system shall display reservation details when a user views or selects a reservation within the calendar. |

## Non-Functional Requirements

### Security

| ID | Requirement |
| :--- | :--- |
| NFR1 | The system shall ensure each account is associated with only one registered user. |
| NFR2 | The system shall require users to authenticate before accessing reservation features. |
| NFR3 | The system shall prevent general users from viewing, modifying, or deleting another user's reservations. |
| NFR4 | The system shall securely store user credentials and sensitive account information. |
| NFR5 | The system shall terminate the active user session immediately upon logout. |

### Performance

| ID | Requirement |
| :--- | :--- |
| NFR6 | The system shall load each application page within 2 seconds under normal network conditions. |
| NFR7 | The system shall update room availability within 2 seconds of a reservation being created or canceled. |
| NFR8 | The system shall retrieve and display a user's reservations within 2 seconds of page load. |
| NFR9 | The system shall support multiple concurrent users accessing and querying room availability simultaneously without service degradation. |
| NFR10 | The system shall process and confirm reservation requests within 3 seconds during normal usage. |

### Usability

| ID | Requirement |
| :--- | :--- |
| NFR11 | The system shall provide an intuitive interface that enables users to complete a room reservation in five steps or fewer. |
| NFR12 | The system shall maintain a consistent layout, color scheme, and navigation structure across all application pages. |
| NFR13 | The system shall display clear confirmation messages whenever a reservation is successfully created or canceled. |
| NFR14 | The system shall display clear, descriptive error messages when a page fails to load or a booking action cannot be completed. |
| NFR15 | The system shall use readable typography, clearly labeled controls, and accessible navigation throughout the application. |

### Reliability and Data Integrity

| ID | Requirement |
| :--- | :--- |
| NFR16 | The system shall prevent multiple users from reserving the same room for overlapping time periods. |
| NFR17 | The system shall ensure reservation records remain accurate and consistent whenever reservations are created, modified, or canceled. |
| NFR18 | The system shall preserve user session and reservation data when navigating between application pages. |
| NFR19 | The system shall persist all user account and reservation records across application restarts. |
| NFR20 | The system shall reject and prevent incomplete, out-of-hours, or invalid reservations from being saved to the database. |

### Compatibility and Maintainability

| ID | Requirement |
| :--- | :--- |
| NFR21 | The system shall render and function properly on the latest versions of major desktop web browsers (Chrome, Firefox, Edge, and Safari). |
| NFR22 | The system shall adapt its layout responsively across desktop, tablet, and mobile screen sizes. |
| NFR23 | The system shall separate business logic (validation, availability, and reservation services) from the user interface to simplify future maintenance. |
| NFR24 | The system shall allow library administrators to update room details (capacity, operating hours, and active status) without modifying application source code. |
| NFR25 | The system shall enforce consistent date and time formatting across all pages and database records to prevent display discrepancies. |

# Change Management Plan

The purpose of this change management plan is to help the library transition from its existing room reservation process to our Library Reservation System. The plan follows the three stages of change management discussed in class: Unfreeze, Move, and Refreeze.

## 1. Preparing for Change (Unfreeze)

Before introducing the new system, we need to prepare library staff, management, and students for the change. We will work with library staff and management to understand their current reservation process and identify any differences between their existing system and our application.

Some students and employees may be hesitant to use a new system because they are comfortable with the existing process. To address this, we will use two change management approaches:

- **Rational-Empirical Approach:** We will explain the benefits of the new system, such as checking room availability online, reducing manual work, preventing double bookings, and allowing students to manage their own reservations.
- **Normative-Reeducation Approach:** We will involve library employees in the transition, provide training, and encourage them to become comfortable with the new reservation process.

The library will inform students and employees about the new reservation system through university emails, the library website, and announcements at the service desk. Employees will also have opportunities to share their concerns and suggestions before deployment.

## 2. Transitioning to the New System (Move)

### 2.1 User Training

Students will be provided with a simple user guide containing screenshots and instructions for signing in, checking room availability, making reservations, cancelling reservations, and viewing reservation history.

Library employees will receive a demonstration of the application before deployment. They will be given an opportunity to practice making and cancelling reservations in a test environment. This will help them understand the system and assist students who experience difficulties.

The IT department will receive the installation instructions, database documentation, and other technical information available in our GitHub repository.

The training materials should be simple and easy to follow, even for first-time users. Feedback from students and employees will also help us identify areas where the interface may need improvement.

### 2.2 System Integration

Our application uses Streamlit for the user interface, Python for the reservation logic, and PostgreSQL for data storage.

We will work with the library's IT department to install the application in a suitable environment. The necessary software dependencies, database connection, and authentication settings will be configured and tested before deployment.

The library's existing room information, operating hours, and reservation policies will be reviewed to ensure that they are compatible with our system. Existing reservations should also be transferred or reconciled to prevent conflicts during the transition.

The current Google authentication method will need to be reviewed to ensure that it meets the institution's authentication and security requirements.

Once the application is ready, a link to the reservation system can be added to the existing library website so that students can access it easily.

### 2.3 Deployment Strategy

We will use a gradual deployment approach, similar to the Canary deployment strategy discussed in class. The system will initially be introduced to a small group of users and a limited number of study rooms.

During this period, students and library employees will test the main features of the application and provide feedback. We will verify that reservations are created correctly, overlapping bookings are prevented, and cancelled reservations become available again.

Each room should use only one reservation system during the transition to avoid double bookings. Once major issues have been resolved, staff training is complete, and library management approves the system, it can be made available to all intended users.

Before deployment, existing reservation data should be backed up, and the backup should be checked to ensure that the data can be recovered if necessary.

If a serious problem occurs during deployment, the library can temporarily return to its previous reservation process. Existing reservations must be reconciled before switching between the two systems to prevent data loss and booking conflicts.

## 3. Support and Maintenance (Refreeze)

After deployment, we will focus on keeping the system running smoothly.

### 3.1 Issue Identification and Resolution

Students and employees should be able to report problems through the library service desk or IT support.

The following process will be used to resolve issues:

1. Record the issue and identify its impact on users.
2. Assign the issue to the appropriate developer or IT employee.
3. Identify the cause of the problem.
4. Develop and test a solution.
5. Perform regression testing to ensure that the changes have not introduced new problems.
6. Deploy the corrected version and confirm that the issue has been resolved.
7. Update the documentation if necessary.

Issues affecting system availability, security, or reservation accuracy should be given higher priority than minor interface problems.

For example, if a student reports a double booking, the development team or IT department should investigate the reservation logic and database constraints. After resolving the issue, overlapping and simultaneous reservation requests should be tested again to ensure that the problem has been fixed.

### 3.2 Ongoing Support and Maintenance

The library's IT department will be responsible for maintaining the application after deployment. Regular maintenance should include checking application availability, reviewing errors, updating software dependencies, and backing up the database.

Following the DevOps principles discussed in class, developers and IT employees should communicate regularly, share feedback, and automate repetitive tasks where possible. Any software updates should be tested before being introduced into the live environment.

### 3.3 Evaluating the Change

Library management should periodically review the effectiveness of the new system by considering:

- How frequently students use the application.
- Whether reservation conflicts have decreased.
- Whether library employees can assist users effectively.
- The number and types of reported issues.
- Feedback from students and employees.

Based on these results, the library can identify areas that require additional training, maintenance, or future improvements.


# Traceability links

This section maps the project's finalized UML design artifacts (use case diagram, class diagram, and activity diagrams) to the Functional Requirements (FR) and Non-Functional Requirements (NFR) defined above. Every software artifact is linked to at least one requirement. Cross-cutting environmental requirements that are not represented in UML design diagrams (such as `NFR21` for browser compatibility) are left unlinked (`TBD`).

## Use Case Diagram Traceability

| Artifact ID | Artifact Name | Requirement ID |
| :--- | :--- | :--- |
| UseCase1 | Sign In | FR1, FR2, FR4, NFR1, NFR2, NFR4, NFR5 |
| UseCase2 | View Room Availability | FR6, FR7, FR10, NFR6, NFR7, NFR9, NFR22 |
| UseCase3 | Reserve a Room | FR3, FR6, FR7, FR8, FR9, FR10, NFR7, NFR10, NFR11, NFR13, NFR14, NFR16, NFR17, NFR20, NFR25 |
| UseCase4 | View Upcoming Reservations | FR3, FR5, FR11, FR12, NFR3, NFR8, NFR18, NFR25 |
| UseCase5 | Cancel Reservation | FR13, FR14, FR15, NFR3, NFR7, NFR13, NFR14, NFR17 |
| UseCase6 | View Reservation History | FR16, FR17, FR18, FR19, FR20, NFR3, NFR8, NFR19, NFR25 |
| UseCase7 | View Reservation Calendar | FR21, FR22, FR23, FR24, FR25, NFR6, NFR12, NFR15, NFR22, NFR25 |

## Class Diagram Traceability

| Artifact Name | Requirement ID |
| :--- | :--- |
| User | FR1, FR2, FR3, FR4, FR5, NFR1, NFR2, NFR3, NFR4, NFR5, NFR19 |
| Reservation | FR3, FR8, FR11, FR12, FR13, FR16, FR17, FR18, FR19, FR20, FR21, FR25, NFR16, NFR17, NFR18, NFR19, NFR25 |
| Room | FR7, FR10, FR12, FR17, FR25, NFR7, NFR24 |
| ReservationService | FR3, FR5, FR8, FR11, FR13, FR16, FR19, FR20, FR21, NFR3, NFR7, NFR8, NFR9, NFR10, NFR13, NFR17, NFR18, NFR19, NFR20, NFR23 |
| ReservationValidator | FR6, FR7, FR9, FR10, NFR16, NFR20, NFR23, NFR24, NFR25 |
| RoomAvailability | FR6, FR7, FR9, FR10, NFR7, NFR9, NFR16, NFR23 |

## Activity Diagram Traceability

| Artifact ID | Artifact Name | Requirement ID |
| :--- | :--- | :--- |
| [final Activity diagram diagram reserve a room.pdf](../artifacts/final%20Activity%20diagram%20diagram%20reserve%20a%20room.pdf) | Reserve a Room | FR3, FR6, FR7, FR8, FR9, FR10, NFR2, NFR7, NFR10, NFR11, NFR13, NFR14, NFR16, NFR17, NFR20 |
| [final Activity diagram diagram cancel a reservation.pdf](../artifacts/final%20Activity%20diagram%20diagram%20cancel%20a%20reservation.pdf) | Cancel a Reservation | FR5, FR11, FR12, FR13, FR14, FR15, FR18, NFR2, NFR3, NFR7, NFR8, NFR13, NFR14, NFR17 |

# Software Artifacts

This section provides direct links to all software engineering artifacts created for the Library Study Room Reservation System throughout the semester, including midterm models and finalized design diagrams stored in the repository's `artifacts/` directory.

## Final Design Artifacts
* [Final Use Case Diagram](../artifacts/final%20Use%20case%20diagram.pdf)
* [Final Class Diagram, Descriptions, and Object Diagram](../artifacts/final%20Class%20diagram-descriptions-object%20diagram.pdf)
* [Final Activity Diagram — Reserve a Room](../artifacts/final%20Activity%20diagram%20diagram%20reserve%20a%20room.pdf)
* [Final Activity Diagram — Cancel a Reservation](../artifacts/final%20Activity%20diagram%20diagram%20cancel%20a%20reservation.pdf)

## Earlier & Midterm Artifacts
* [System Request — Study Room Booking System](../artifacts/In+class+system+request.pdf)
* [Initial Use Case and Activity Diagrams (In-Class Activity 2)](../artifacts/use%20case%20diagrams%20and%20activity%20diagrams.pdf)
* [CRC Card and Initial Class Diagram (In-Class Activity 3)](../artifacts/CRC%20card%20and%20class%20diagram.pdf)
* [Sequence Diagram and State Machine Diagram](../artifacts/sequence%20diagram%20and%20a%20state%20machine%20diagram.pdf)
