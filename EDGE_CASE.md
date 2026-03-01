# Document your edge case here
- To get marks for this section you will need to explain to your tutor:
1) The edge case you identified

When get student/ POST didn't provide mark(ie. mark is missing, not given from user)

README.md didn't specify what to do when mark is None or missing, especially when /status wants to calculate status for all students, some student's mark may be missing.


2) How you have accounted for this in your implementation

In app.py's create_student(), when mark is missing then defaults to 0. when mark is provided, then parse to int between 0-100. (Otherwise return 404)

In database, it stores mark as Integer, by defaults mark to 0 it ensures data structure maintainability, so that when mark is missing from frontend, backend won't returning error or do sudden shut down.