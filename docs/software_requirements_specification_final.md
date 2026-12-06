# Overview
This is our SRS document. This document defines all the functional and non-functional requirements for our system. we will be updating this as we continue the project.  This is just the source of truth document for what we plan to include in our system. 
# Functional Requirements
1. Account Feature
   - The system shall allow users to create an account.
   - The system shall assign the user student role.
   - The system shall keep reservations under user account.
   - The system shall allow user to log out of thier account.
   - The system shall allow users to view only their upcoming reservations.
2. Book a Room Page
   - The system shall allow the user to pick thier reservation duration for the reservation.
   - The system shall allow a user to look at future dates to find available rooms.
   - The system shall generate a unique id for each reservation.
   - The system shall allow a user to pick a start time.
   - The system shall hide time slots or rooms that are not available.
3.  View reservation Page
   - The system shall allow the user to view active reservations.
   - The system shall display important reservation details.
   - The system shall allow a user to cancel an active reservation.
   - The system shall allow the user to comfirm cancellation.
   - The system shall allow the user to keep reservation if cancellation button is pressed.
4.  Reservation History Page
   - The system shall allow users to view cancelled reservations.
   - The system shall show important reservation info.
   - The system shall show exact date and time of cancellation.
5.  Calendar Page
   - The system shall allow the user to view active reservations within the calendar.
   - The system shall allow the user to select different months.
   - The system shall specify todays date.
   - The system shall be able to navigate back to todays date on the calendar.
   - The system shall show reservation details within the calendar view.
# Non-Functional Requirements
1. Security
   - The system shall make sure each account is associated with only one registred user.
   - The system shall require users to authenticate before access reservation site.
   - The system shall prevent other users from viewing, modifying, or deleating another user's reservation.
   - The system shall securely store user credentials and sensitive account information.
   - The system shall allow users to log out.
2. Performance
   - The system shall load each application page quickly.
   - The system shall immediately update room availability within a couple secconds of the reservation being created or cancelled.
   - The system shall retrieve and display a user's reservation withing a couple of secconds.
   - The system shall support multiple users accessing the reservation system simultaneously.
   - The system shall process reservation requests without noticable delays during normal usage. 
3. Usability
   - The system shall provide a user interface that allow users to completea a room reservaion easily.
   - The system shall maintain a consisten layout and design across all application pages.
   - The system shall provide confirmation messages when reservations are created or cancelled.
   - The system shall display error messages when site is not loading.
   - The system shall have readable text, clearly labeled buttons, and easy navigation throughout the site.
4. Reliability and Data Integrity
   - The system shall prevent multiple users from reserving the same room for overlapping time periods.
   - The system shall ensure that reservation information remains accurate when reservations are created, modified or cancelled.
   - The system shall preserve reservation records when users go between application pages.
   - The system shall maintian reservation and account information when the application is restarted.
   - The system shall prevent incomplete or invalid reservations from being saved into the database.
