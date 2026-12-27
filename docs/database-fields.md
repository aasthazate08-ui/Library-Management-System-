Library Management System
Database Fields and Data Requirements

Prepared by: Student 3
Project: Library Management System
Technology: Python and SQLite

1. Introduction

The purpose of this document is to identify the data fields required for the Library Management System.

The system will maintain information about books, members, loan transactions, and reservations using an SQLite database.

2. Database Entities

The system contains four main entities:

Book
Member
Loan
Reservation
3. Book Entity
Field	            Description	               Required	 Unique
book_id         	Book identification number	Yes	      Yes
title	            Book title	                Yes       No
author	            Author name	                Yes	      No
ISBN	            International book number	No	      Yes
category	        Book category	            No	      No
publisher	        Publisher name	            No	      No
publication_year	Publication year	        No	      No
total_copies	    Total copies	            Yes	      No
available_copies	Available copies	        Yes	      No

Primary Key: book_id

4. Member Entity
Field	            Description	              Required	Unique
member_id	    Member identification number	Yes 	Yes
name	        Full name	                    Yes 	No
email	        Email address	                Yes 	Yes
phone	        Contact number	                No  	No
address	        Residential address	            No	    No
join_date	    Registration date	            Yes 	No
status	        Active or inactive	            Yes  	No

Primary Key: member_id

5. Loan Entity
Field	   Description	        Required Unique
loan_id	    Loan transaction ID	 Yes      Yes
book_id     Borrowed book ID     Yes	  No
member_id	Borrowing member ID	 Yes	  No
issue_date	Issue date	         Yes	  No
due_date	Expected return date Yes	  No
return_date	Actual return date	 No 	  No
status	    Loan status	         Yes	  No

Primary Key: loan_id

Foreign Keys:

book_id references Book(book_id).
member_id references Member(member_id).
6. Reservation Entity
Field	         Description	 Required	Unique
reservation_id	 Reservation ID  	 Yes	Yes
book_id     	 Reserved book ID	 Yes	No
member_id	     Reserving member ID Yes	No
reservation_date Reservation date	 Yes	No
status	         Reservation status	 Yes	No

Primary Key: reservation_id

Foreign Keys:

book_id references Book(book_id).
member_id references Member(member_id).
7. Database Relationships
One book can have multiple loan records over time.
One member can have multiple loan records.
One member can make multiple reservations.
One book can have multiple reservation records over time.
8. Data Validation Rules
Book ID must be unique.
Member ID must be unique.
Email must be unique.
Required fields cannot be empty.
Available copies cannot be greater than total copies.
A book cannot be issued when no copies are available.
Return date can remain empty until the book is returned.
Loan and reservation records must reference valid books and members.
9. Conclusion

The database field requirements have been identified for all four main entities. These fields will help maintain accurate library records and support book management, member management, issuing, returning, reservations, and overdue tracking.