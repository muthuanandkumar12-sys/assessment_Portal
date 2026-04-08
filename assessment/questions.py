"""
Question bank — all 20 domains.
Each domain: 10 MCQ + 5 basic reasoning + 2 basic coding questions.
"""

QUESTION_BANK = {

    # ─────────────────────────────── PYTHON ───────────────────────────────
    "Python": {
        "mcq": [
            {"id":"py_mcq_1","question":"Which keyword is used to define a function in Python?","options":["func","def","function","define"],"answer":"def"},
            {"id":"py_mcq_2","question":"What is the output of print(type([]))?","options":["<class 'list'>","<class 'array'>","<class 'tuple'>","<class 'dict'>"],"answer":"<class 'list'>"},
            {"id":"py_mcq_3","question":"Which of the following is immutable in Python?","options":["List","Dictionary","Tuple","Set"],"answer":"Tuple"},
            {"id":"py_mcq_4","question":"What does len() function return?","options":["Last element","Length of object","Type of object","Memory size"],"answer":"Length of object"},
            {"id":"py_mcq_5","question":"Which operator is used for floor division?","options":["/","//","%","**"],"answer":"//"},
            {"id":"py_mcq_6","question":"What is the correct way to create a dictionary?","options":["d = {}","d = []","d = ()","d = <>"],"answer":"d = {}"},
            {"id":"py_mcq_7","question":"Which method adds an element to the end of a list?","options":["add()","insert()","append()","extend()"],"answer":"append()"},
            {"id":"py_mcq_8","question":"What does bool(0) return?","options":["True","False","0","None"],"answer":"False"},
            {"id":"py_mcq_9","question":"Which method removes the last element from a list?","options":["remove()","delete()","pop()","discard()"],"answer":"pop()"},
            {"id":"py_mcq_10","question":"How do you open a file for reading in Python?","options":["open('f','w')","open('f','r')","open('f','a')","open('f','x')"],"answer":"open('f','r')"},
        ],
        "reasoning": [
            {"id":"py_r_1","question":"What is the difference between a list and a tuple in Python?"},
            {"id":"py_r_2","question":"What is indentation in Python and why is it important?"},
            {"id":"py_r_3","question":"What is the difference between '==' and 'is' in Python?"},
            {"id":"py_r_4","question":"What are Python loops? Name two types of loops."},
            {"id":"py_r_5","question":"What is a function in Python? Why do we use functions?"},
        ],
        "coding": [
            {"id":"py_c_1","question":"Write a Python program to print numbers from 1 to 10 using a for loop."},
            {"id":"py_c_2","question":"Write a Python function that takes two numbers and returns their sum."},
        ]
    },

    # ─────────────────────────── PYTHON + WEB DESIGN ──────────────────────
    "Python + Web Design": {
        "mcq": [
            {"id":"pwd_mcq_1","question":"What does HTML stand for?","options":["Hyper Text Markup Language","High Text Machine Language","Hyper Transfer Markup Language","None"],"answer":"Hyper Text Markup Language"},
            {"id":"pwd_mcq_2","question":"Which tag is used to create a hyperlink?","options":["<link>","<a>","<href>","<url>"],"answer":"<a>"},
            {"id":"pwd_mcq_3","question":"What does CSS stand for?","options":["Computer Style Sheets","Cascading Style Sheets","Creative Style System","Colorful Style Syntax"],"answer":"Cascading Style Sheets"},
            {"id":"pwd_mcq_4","question":"Which Python framework is used for web development?","options":["NumPy","Pandas","Flask","Matplotlib"],"answer":"Flask"},
            {"id":"pwd_mcq_5","question":"Which HTML tag defines a paragraph?","options":["<p>","<para>","<pg>","<text>"],"answer":"<p>"},
            {"id":"pwd_mcq_6","question":"Which CSS property changes text color?","options":["text-color","font-color","color","foreground"],"answer":"color"},
            {"id":"pwd_mcq_7","question":"What is the default display of a <div>?","options":["inline","block","flex","grid"],"answer":"block"},
            {"id":"pwd_mcq_8","question":"Which HTML element is the largest heading?","options":["<h6>","<h3>","<h1>","<heading>"],"answer":"<h1>"},
            {"id":"pwd_mcq_9","question":"Which Python keyword is used to return a value from a function?","options":["send","yield","return","output"],"answer":"return"},
            {"id":"pwd_mcq_10","question":"Which tag is used to insert an image in HTML?","options":["<image>","<img>","<pic>","<photo>"],"answer":"<img>"},
        ],
        "reasoning": [
            {"id":"pwd_r_1","question":"What is the difference between HTML and CSS?"},
            {"id":"pwd_r_2","question":"What is a web framework? Why do we use Flask or Django?"},
            {"id":"pwd_r_3","question":"What is the difference between a class and an id in CSS?"},
            {"id":"pwd_r_4","question":"What is a responsive website?"},
            {"id":"pwd_r_5","question":"What is the role of Python in web development?"},
        ],
        "coding": [
            {"id":"pwd_c_1","question":"Write a simple HTML page with a heading 'Hello World' and a paragraph 'Welcome to Python Web'."},
            {"id":"pwd_c_2","question":"Write a basic Flask route that returns 'Hello Student' when visiting the home page '/'."},
        ]
    },

    # ──────────────────────── PYTHON FULL STACK ───────────────────────────
    "Python Full Stack": {
        "mcq": [
            {"id":"pfs_mcq_1","question":"What does MVC stand for?","options":["Model View Controller","Main Visual Component","Module View Creator","None"],"answer":"Model View Controller"},
            {"id":"pfs_mcq_2","question":"Which command creates Django migrations?","options":["python manage.py migrate","python manage.py makemigrations","python manage.py startapp","python manage.py db"],"answer":"python manage.py makemigrations"},
            {"id":"pfs_mcq_3","question":"What is an API?","options":["Application Programming Interface","Applied Program Integration","Automated Process Interface","None"],"answer":"Application Programming Interface"},
            {"id":"pfs_mcq_4","question":"Which HTTP method is used to send data to the server?","options":["GET","POST","DELETE","PUT"],"answer":"POST"},
            {"id":"pfs_mcq_5","question":"What is a Django model?","options":["A Python class that maps to a database table","An HTML template","A URL pattern","A middleware"],"answer":"A Python class that maps to a database table"},
            {"id":"pfs_mcq_6","question":"What does JSON stand for?","options":["JavaScript Object Notation","Java Structured Object","JavaScript Ordered Naming","None"],"answer":"JavaScript Object Notation"},
            {"id":"pfs_mcq_7","question":"Which HTTP status code means success?","options":["404","500","200","301"],"answer":"200"},
            {"id":"pfs_mcq_8","question":"What is the purpose of urls.py in Django?","options":["Store database settings","Define URL patterns","Manage static files","Configure templates"],"answer":"Define URL patterns"},
            {"id":"pfs_mcq_9","question":"What is a virtual environment in Python?","options":["An isolated Python environment","A graphics tool","A web browser","A code editor"],"answer":"An isolated Python environment"},
            {"id":"pfs_mcq_10","question":"What is CRUD?","options":["Create Read Update Delete","Copy Run Update Deploy","Create Run Use Delete","None"],"answer":"Create Read Update Delete"},
        ],
        "reasoning": [
            {"id":"pfs_r_1","question":"What is the difference between frontend and backend development?"},
            {"id":"pfs_r_2","question":"What is a database? Why do we use it in web applications?"},
            {"id":"pfs_r_3","question":"What is the purpose of a REST API?"},
            {"id":"pfs_r_4","question":"What is Django and why is it used?"},
            {"id":"pfs_r_5","question":"What is the difference between GET and POST requests?"},
        ],
        "coding": [
            {"id":"pfs_c_1","question":"Write a Django model for a Student with fields: name (CharField), age (IntegerField), and course (CharField)."},
            {"id":"pfs_c_2","question":"Write a Python function that takes a list of numbers and returns the largest number."},
        ]
    },

    # ────────────────────────────── WEB DESIGN ────────────────────────────
    "Web Design": {
        "mcq": [
            {"id":"wd_mcq_1","question":"Which HTML tag creates a numbered list?","options":["<ul>","<ol>","<li>","<list>"],"answer":"<ol>"},
            {"id":"wd_mcq_2","question":"Which CSS property sets the background color?","options":["color","bg-color","background-color","fill"],"answer":"background-color"},
            {"id":"wd_mcq_3","question":"What does 'px' stand for in CSS?","options":["Percentage","Pixels","Point","Plex"],"answer":"Pixels"},
            {"id":"wd_mcq_4","question":"Which HTML tag is used for a table row?","options":["<td>","<th>","<tr>","<table>"],"answer":"<tr>"},
            {"id":"wd_mcq_5","question":"Which property makes text bold in CSS?","options":["font-style:bold","text-weight:bold","font-weight:bold","text-bold:yes"],"answer":"font-weight:bold"},
            {"id":"wd_mcq_6","question":"Which tag creates a line break in HTML?","options":["<break>","<lb>","<br>","<hr>"],"answer":"<br>"},
            {"id":"wd_mcq_7","question":"What is the purpose of the alt attribute in <img>?","options":["Set image size","Alternate text for accessibility","Link to another image","Animation label"],"answer":"Alternate text for accessibility"},
            {"id":"wd_mcq_8","question":"Which CSS unit is relative to parent element font size?","options":["px","em","vw","rem"],"answer":"em"},
            {"id":"wd_mcq_9","question":"Which HTML tag is used to define navigation links?","options":["<menu>","<nav>","<links>","<navigation>"],"answer":"<nav>"},
            {"id":"wd_mcq_10","question":"What does SEO stand for?","options":["Search Engine Optimization","Site Editing Operations","Structured Element Organization","None"],"answer":"Search Engine Optimization"},
        ],
        "reasoning": [
            {"id":"wd_r_1","question":"What is the difference between UI and UX?"},
            {"id":"wd_r_2","question":"Why is responsive web design important?"},
            {"id":"wd_r_3","question":"What is the difference between inline and block elements in HTML?"},
            {"id":"wd_r_4","question":"What is the box model in CSS?"},
            {"id":"wd_r_5","question":"What is the purpose of the <head> tag in HTML?"},
        ],
        "coding": [
            {"id":"wd_c_1","question":"Write HTML code to create a table with 2 rows and 3 columns with headers Name, Age, and Course."},
            {"id":"wd_c_2","question":"Write CSS to make a div with width 200px, height 100px, background color blue, and centered text."},
        ]
    },

    # ─────────────────────────────── CORE JAVA ────────────────────────────
    "Core Java": {
        "mcq": [
            {"id":"cj_mcq_1","question":"What is the size of int in Java?","options":["8 bits","16 bits","32 bits","64 bits"],"answer":"32 bits"},
            {"id":"cj_mcq_2","question":"Which keyword creates an object in Java?","options":["create","object","new","make"],"answer":"new"},
            {"id":"cj_mcq_3","question":"What is the parent class of all Java classes?","options":["Base","Main","Object","Root"],"answer":"Object"},
            {"id":"cj_mcq_4","question":"Which keyword is used to inherit a class?","options":["implements","extends","inherits","super"],"answer":"extends"},
            {"id":"cj_mcq_5","question":"What is the default value of boolean in Java?","options":["true","false","null","0"],"answer":"false"},
            {"id":"cj_mcq_6","question":"Which method is the entry point of a Java program?","options":["start()","run()","main()","init()"],"answer":"main()"},
            {"id":"cj_mcq_7","question":"Which collection maintains insertion order and allows duplicates?","options":["HashSet","TreeSet","ArrayList","HashMap"],"answer":"ArrayList"},
            {"id":"cj_mcq_8","question":"What does JVM stand for?","options":["Java Virtual Machine","Java Variable Manager","Java Version Module","None"],"answer":"Java Virtual Machine"},
            {"id":"cj_mcq_9","question":"Which keyword prevents method overriding?","options":["static","private","final","abstract"],"answer":"final"},
            {"id":"cj_mcq_10","question":"Which exception is thrown when dividing by zero?","options":["NullPointerException","ArithmeticException","NumberFormatException","IndexOutOfBoundsException"],"answer":"ArithmeticException"},
        ],
        "reasoning": [
            {"id":"cj_r_1","question":"What is the difference between a class and an object in Java?"},
            {"id":"cj_r_2","question":"What is method overloading in Java? Give an example."},
            {"id":"cj_r_3","question":"What is the difference between == and .equals() in Java?"},
            {"id":"cj_r_4","question":"What is a constructor in Java? Why is it used?"},
            {"id":"cj_r_5","question":"What is the difference between public, private, and protected access modifiers?"},
        ],
        "coding": [
            {"id":"cj_c_1","question":"Write a Java program to print numbers from 1 to 5 using a for loop."},
            {"id":"cj_c_2","question":"Write a Java method that takes two integers and returns the larger number."},
        ]
    },

    # ─────────────────────── CORE JAVA + ADVANCED JAVA ───────────────────
    "Core Java + Advanced Java": {
        "mcq": [
            {"id":"cjaj_mcq_1","question":"What is a Servlet?","options":["A Java class that handles HTTP requests","A database tool","A frontend framework","A testing library"],"answer":"A Java class that handles HTTP requests"},
            {"id":"cjaj_mcq_2","question":"What does JDBC stand for?","options":["Java Database Connectivity","Java Data Bridge","Java Direct Binary","None"],"answer":"Java Database Connectivity"},
            {"id":"cjaj_mcq_3","question":"Which annotation is used in Spring for a REST controller?","options":["@Component","@RestController","@Service","@Entity"],"answer":"@RestController"},
            {"id":"cjaj_mcq_4","question":"What is Hibernate used for?","options":["GUI development","Object-Relational Mapping","Network programming","Unit testing"],"answer":"Object-Relational Mapping"},
            {"id":"cjaj_mcq_5","question":"What does JSP stand for?","options":["Java Server Pages","Java Static Protocol","Java Scripting Platform","None"],"answer":"Java Server Pages"},
            {"id":"cjaj_mcq_6","question":"What is the use of @Override annotation?","options":["Create new methods","Mark overriding methods","Make methods final","Increase performance"],"answer":"Mark overriding methods"},
            {"id":"cjaj_mcq_7","question":"Which class is used to make HTTP connections in Java?","options":["HttpURLConnection","URLConnection","WebClient","HttpClient"],"answer":"HttpURLConnection"},
            {"id":"cjaj_mcq_8","question":"What is the default scope of a Spring Bean?","options":["prototype","request","session","singleton"],"answer":"singleton"},
            {"id":"cjaj_mcq_9","question":"Which method commits a transaction in JDBC?","options":["commit()","save()","push()","execute()"],"answer":"commit()"},
            {"id":"cjaj_mcq_10","question":"What is dependency injection?","options":["Injecting SQL","Providing objects to a class externally","Importing packages","Adding features"],"answer":"Providing objects to a class externally"},
        ],
        "reasoning": [
            {"id":"cjaj_r_1","question":"What is the difference between a Servlet and a JSP?"},
            {"id":"cjaj_r_2","question":"What is JDBC? How does Java connect to a database?"},
            {"id":"cjaj_r_3","question":"What is the difference between GET and POST methods in a Servlet?"},
            {"id":"cjaj_r_4","question":"What is Spring Framework? Why is it popular?"},
            {"id":"cjaj_r_5","question":"What is an ORM? How does Hibernate help?"},
        ],
        "coding": [
            {"id":"cjaj_c_1","question":"Write a Java class with a main method that prints 'Hello from Servlet' to the console."},
            {"id":"cjaj_c_2","question":"Write a Java method that accepts a name and age and prints 'Name: X, Age: Y'."},
        ]
    },

    # ──────────────────────────── JAVA FULL STACK ─────────────────────────
    "Java Full Stack": {
        "mcq": [
            {"id":"jfs_mcq_1","question":"What is Spring Boot?","options":["A Java IDE","A framework that simplifies Spring setup","A database tool","A testing framework"],"answer":"A framework that simplifies Spring setup"},
            {"id":"jfs_mcq_2","question":"What is Maven?","options":["A testing tool","A dependency manager and build tool","A UI framework","A database"],"answer":"A dependency manager and build tool"},
            {"id":"jfs_mcq_3","question":"Which annotation maps a class to a database table in JPA?","options":["@Table","@Database","@Entity","@Model"],"answer":"@Entity"},
            {"id":"jfs_mcq_4","question":"What does REST stand for?","options":["Representational State Transfer","Remote Execution System","Rapid Exchange","None"],"answer":"Representational State Transfer"},
            {"id":"jfs_mcq_5","question":"Which HTTP status means Not Found?","options":["200","401","404","500"],"answer":"404"},
            {"id":"jfs_mcq_6","question":"What does CORS stand for?","options":["Cross-Origin Resource Sharing","Client Object Rendering","Compiled Output Runtime","None"],"answer":"Cross-Origin Resource Sharing"},
            {"id":"jfs_mcq_7","question":"What is JPA?","options":["Java Processing API","Java Persistence API","Java Protocol Architecture","None"],"answer":"Java Persistence API"},
            {"id":"jfs_mcq_8","question":"Which file holds Spring Boot configuration?","options":["web.xml","pom.xml","application.properties","config.java"],"answer":"application.properties"},
            {"id":"jfs_mcq_9","question":"Which annotation makes a method handle GET requests in Spring?","options":["@PostMapping","@GetMapping","@RequestParam","@PathVariable"],"answer":"@GetMapping"},
            {"id":"jfs_mcq_10","question":"What is the purpose of Postman?","options":["Java IDE","API testing tool","Database client","Build tool"],"answer":"API testing tool"},
        ],
        "reasoning": [
            {"id":"jfs_r_1","question":"What is the difference between Spring and Spring Boot?"},
            {"id":"jfs_r_2","question":"What is a REST API? How does it work?"},
            {"id":"jfs_r_3","question":"What is the difference between @Controller and @RestController?"},
            {"id":"jfs_r_4","question":"What is an entity class in Spring Boot JPA?"},
            {"id":"jfs_r_5","question":"What is the difference between frontend and backend in a full stack project?"},
        ],
        "coding": [
            {"id":"jfs_c_1","question":"Write a Spring Boot REST controller with a GET endpoint '/hello' that returns 'Hello Student'."},
            {"id":"jfs_c_2","question":"Write a Java Entity class for Student with fields id, name, and course."},
        ]
    },

    # ─────────────────────────── WEB DESIGN + REACT ───────────────────────
    "Web Design + React": {
        "mcq": [
            {"id":"wdr_mcq_1","question":"What is JSX in React?","options":["A new language","JavaScript XML syntax","A CSS preprocessor","A database query language"],"answer":"JavaScript XML syntax"},
            {"id":"wdr_mcq_2","question":"Which hook manages state in React?","options":["useEffect","useState","useContext","useReducer"],"answer":"useState"},
            {"id":"wdr_mcq_3","question":"What is the virtual DOM?","options":["A copy of real DOM for efficient updates","A server-side technique","A CSS-in-JS library","A testing framework"],"answer":"A copy of real DOM for efficient updates"},
            {"id":"wdr_mcq_4","question":"How do you pass data from parent to child in React?","options":["Using state","Using props","Using context","Using refs"],"answer":"Using props"},
            {"id":"wdr_mcq_5","question":"Which command creates a new React app?","options":["react init app","create-react-app myapp","npm start react","react new myapp"],"answer":"create-react-app myapp"},
            {"id":"wdr_mcq_6","question":"What does useState return?","options":["Only state value","Only setter function","State value and setter function","A promise"],"answer":"State value and setter function"},
            {"id":"wdr_mcq_7","question":"Which CSS property is used for flexible layouts?","options":["float","display:flex","position:absolute","margin:auto"],"answer":"display:flex"},
            {"id":"wdr_mcq_8","question":"What is the purpose of key prop in React lists?","options":["Styling items","Helping React identify changed items","Setting order","Enabling events"],"answer":"Helping React identify changed items"},
            {"id":"wdr_mcq_9","question":"What is Figma used for?","options":["Writing React code","UI/UX prototyping","Database design","API testing"],"answer":"UI/UX prototyping"},
            {"id":"wdr_mcq_10","question":"Which CSS unit is relative to viewport width?","options":["px","em","vw","rem"],"answer":"vw"},
        ],
        "reasoning": [
            {"id":"wdr_r_1","question":"What is the difference between React state and props?"},
            {"id":"wdr_r_2","question":"What is a React component? What are the two types?"},
            {"id":"wdr_r_3","question":"What is the purpose of useEffect hook in React?"},
            {"id":"wdr_r_4","question":"What is responsive design and how is it achieved with CSS?"},
            {"id":"wdr_r_5","question":"What is the difference between class components and functional components in React?"},
        ],
        "coding": [
            {"id":"wdr_c_1","question":"Write a React functional component that displays 'Hello Student' inside an h1 tag."},
            {"id":"wdr_c_2","question":"Write CSS to create a flexbox row with 3 boxes, each 100px wide and 100px tall, with a gap of 10px."},
        ]
    },

    # ────────────────────────────────── MERN ──────────────────────────────
    "MERN": {
        "mcq": [
            {"id":"mern_mcq_1","question":"What does MERN stand for?","options":["MongoDB Express React Node","MySQL Express React Node","MongoDB Ember React Nginx","None"],"answer":"MongoDB Express React Node"},
            {"id":"mern_mcq_2","question":"Which database is used in MERN stack?","options":["MySQL","PostgreSQL","MongoDB","SQLite"],"answer":"MongoDB"},
            {"id":"mern_mcq_3","question":"What is Express.js?","options":["A CSS framework","A React library","A minimal Node.js web framework","A database ORM"],"answer":"A minimal Node.js web framework"},
            {"id":"mern_mcq_4","question":"What is npm?","options":["Node Package Manager","Node Project Module","New Programming Method","None"],"answer":"Node Package Manager"},
            {"id":"mern_mcq_5","question":"What is Mongoose?","options":["A test framework","An ODM for MongoDB","A React state manager","A Node HTTP server"],"answer":"An ODM for MongoDB"},
            {"id":"mern_mcq_6","question":"What is JWT used for?","options":["Database queries","UI rendering","Authentication","File uploads"],"answer":"Authentication"},
            {"id":"mern_mcq_7","question":"Which React hook runs code after render?","options":["useState","useEffect","useContext","useReducer"],"answer":"useEffect"},
            {"id":"mern_mcq_8","question":"What does .env file store?","options":["Environment variables","React components","MongoDB schema","Routing"],"answer":"Environment variables"},
            {"id":"mern_mcq_9","question":"Which HTTP method deletes a resource?","options":["GET","POST","PUT","DELETE"],"answer":"DELETE"},
            {"id":"mern_mcq_10","question":"What is the default port for React development server?","options":["8080","3000","5000","4200"],"answer":"3000"},
        ],
        "reasoning": [
            {"id":"mern_r_1","question":"What is the role of Node.js in the MERN stack?"},
            {"id":"mern_r_2","question":"What is the difference between SQL and NoSQL databases?"},
            {"id":"mern_r_3","question":"What is Express.js and why is it used?"},
            {"id":"mern_r_4","question":"What is a Schema in Mongoose?"},
            {"id":"mern_r_5","question":"What is CORS and why is it needed in MERN applications?"},
        ],
        "coding": [
            {"id":"mern_c_1","question":"Write a basic Express.js server that listens on port 5000 and returns 'Hello MERN' for a GET request to '/'."},
            {"id":"mern_c_2","question":"Write a Mongoose schema for a Student with name (String), age (Number), and course (String)."},
        ]
    },

    # ──────────────────────────── PYTHON + MYSQL ──────────────────────────
    "Python + MySQL": {
        "mcq": [
            {"id":"pmy_mcq_1","question":"Which library connects Python to MySQL?","options":["pymongo","mysql-connector-python","psycopg2","sqlite3"],"answer":"mysql-connector-python"},
            {"id":"pmy_mcq_2","question":"Which SQL command retrieves data?","options":["INSERT","UPDATE","SELECT","DELETE"],"answer":"SELECT"},
            {"id":"pmy_mcq_3","question":"Which SQL clause filters results?","options":["GROUP BY","ORDER BY","WHERE","HAVING"],"answer":"WHERE"},
            {"id":"pmy_mcq_4","question":"What is a PRIMARY KEY?","options":["First column in table","Unique identifier for each record","Encrypted column","Foreign table reference"],"answer":"Unique identifier for each record"},
            {"id":"pmy_mcq_5","question":"What does cursor.execute() do?","options":["Creates a database","Executes a SQL query","Closes connection","Fetches results"],"answer":"Executes a SQL query"},
            {"id":"pmy_mcq_6","question":"What does connection.commit() do?","options":["Close database","Save changes","Rollback changes","List tables"],"answer":"Save changes"},
            {"id":"pmy_mcq_7","question":"Which SQL function counts rows?","options":["SUM()","MAX()","AVG()","COUNT()"],"answer":"COUNT()"},
            {"id":"pmy_mcq_8","question":"Which SQL keyword removes duplicates?","options":["UNIQUE","DISTINCT","NODUPLICATE","FILTER"],"answer":"DISTINCT"},
            {"id":"pmy_mcq_9","question":"What is a FOREIGN KEY?","options":["Key from another country","Key linking two tables","Non-primary unique key","Encrypted primary key"],"answer":"Key linking two tables"},
            {"id":"pmy_mcq_10","question":"Which SQL command adds a new row?","options":["ADD","CREATE","INSERT INTO","APPEND"],"answer":"INSERT INTO"},
        ],
        "reasoning": [
            {"id":"pmy_r_1","question":"What is a database and why do we use MySQL?"},
            {"id":"pmy_r_2","question":"What is the difference between WHERE and HAVING in SQL?"},
            {"id":"pmy_r_3","question":"What is a primary key and why is it important?"},
            {"id":"pmy_r_4","question":"How does Python connect to a MySQL database? Name the steps."},
            {"id":"pmy_r_5","question":"What is the difference between DELETE and DROP in SQL?"},
        ],
        "coding": [
            {"id":"pmy_c_1","question":"Write Python code to connect to a MySQL database named 'school' using mysql-connector-python."},
            {"id":"pmy_c_2","question":"Write a SQL query to select all students from a 'students' table where age is greater than 18."},
        ]
    },

    # ─────────────────────────── PYTHON + EXCEL ───────────────────────────
    "Python + Excel": {
        "mcq": [
            {"id":"pxl_mcq_1","question":"Which library reads and writes Excel files in Python?","options":["numpy","matplotlib","openpyxl","scipy"],"answer":"openpyxl"},
            {"id":"pxl_mcq_2","question":"Which pandas function reads an Excel file?","options":["pd.read_csv()","pd.read_excel()","pd.open_excel()","pd.load_excel()"],"answer":"pd.read_excel()"},
            {"id":"pxl_mcq_3","question":"What does df.shape return?","options":["Column names","Row count only","(rows, columns) tuple","Data types"],"answer":"(rows, columns) tuple"},
            {"id":"pxl_mcq_4","question":"Which method writes DataFrame to Excel?","options":["df.save_excel()","df.to_excel()","df.write_excel()","df.export_excel()"],"answer":"df.to_excel()"},
            {"id":"pxl_mcq_5","question":"What does df.dropna() do?","options":["Drops all columns","Removes rows with NaN","Fills NaN with 0","Resets index"],"answer":"Removes rows with NaN"},
            {"id":"pxl_mcq_6","question":"Which method shows basic statistics of a DataFrame?","options":["df.info()","df.head()","df.describe()","df.summary()"],"answer":"df.describe()"},
            {"id":"pxl_mcq_7","question":"How do you select multiple columns in pandas?","options":["df['col1','col2']","df[['col1','col2']]","df.get('col1','col2')","df.select('col1','col2')"],"answer":"df[['col1','col2']]"},
            {"id":"pxl_mcq_8","question":"What does df.head() return by default?","options":["Last 5 rows","First 5 rows","All rows","Column names"],"answer":"First 5 rows"},
            {"id":"pxl_mcq_9","question":"Which pandas function groups data?","options":["df.sort()","df.groupby()","df.cluster()","df.partition()"],"answer":"df.groupby()"},
            {"id":"pxl_mcq_10","question":"What does df.fillna(0) do?","options":["Delete NaN rows","Replace NaN with 0","Count NaN values","Find NaN"],"answer":"Replace NaN with 0"},
        ],
        "reasoning": [
            {"id":"pxl_r_1","question":"What is a DataFrame in pandas?"},
            {"id":"pxl_r_2","question":"What is the difference between openpyxl and pandas for Excel?"},
            {"id":"pxl_r_3","question":"What is data cleaning? Why is it important?"},
            {"id":"pxl_r_4","question":"How would you read an Excel file and display the first 5 rows using Python?"},
            {"id":"pxl_r_5","question":"What is the purpose of df.groupby() in pandas?"},
        ],
        "coding": [
            {"id":"pxl_c_1","question":"Write Python code to read an Excel file 'data.xlsx' using pandas and print the first 5 rows."},
            {"id":"pxl_c_2","question":"Write Python code to create a DataFrame with columns Name and Age with 3 rows of data and save it to 'output.xlsx'."},
        ]
    },

    # ─────────────────────────────── EXCEL + SQL ──────────────────────────
    "Excel + SQL": {
        "mcq": [
            {"id":"esql_mcq_1","question":"Which Excel function performs a vertical lookup?","options":["HLOOKUP","XLOOKUP","VLOOKUP","MATCH"],"answer":"VLOOKUP"},
            {"id":"esql_mcq_2","question":"Which SQL command updates existing data?","options":["INSERT","UPDATE","ALTER","MODIFY"],"answer":"UPDATE"},
            {"id":"esql_mcq_3","question":"Which Excel function counts cells meeting a condition?","options":["COUNT","SUM","COUNTIF","SUMIF"],"answer":"COUNTIF"},
            {"id":"esql_mcq_4","question":"What does SQL GROUP BY do?","options":["Sorts results","Groups rows for aggregate functions","Filters records","Joins tables"],"answer":"Groups rows for aggregate functions"},
            {"id":"esql_mcq_5","question":"Which Excel feature creates interactive data summaries?","options":["Charts","Macros","Pivot Tables","Conditional Formatting"],"answer":"Pivot Tables"},
            {"id":"esql_mcq_6","question":"Which SQL clause is used with GROUP BY to filter groups?","options":["WHERE","HAVING","ORDER BY","LIMIT"],"answer":"HAVING"},
            {"id":"esql_mcq_7","question":"What does Excel IF function do?","options":["Always returns TRUE","Returns value based on condition","Counts cells","Sums range"],"answer":"Returns value based on condition"},
            {"id":"esql_mcq_8","question":"Which SQL clause sorts results?","options":["SORT BY","ARRANGE BY","ORDER BY","GROUP BY"],"answer":"ORDER BY"},
            {"id":"esql_mcq_9","question":"Which Excel function adds cells meeting a condition?","options":["COUNT","SUM","COUNTIF","SUMIF"],"answer":"SUMIF"},
            {"id":"esql_mcq_10","question":"Which SQL command deletes all rows from a table?","options":["DELETE","DROP","TRUNCATE","REMOVE"],"answer":"TRUNCATE"},
        ],
        "reasoning": [
            {"id":"esql_r_1","question":"What is the difference between VLOOKUP and a SQL JOIN?"},
            {"id":"esql_r_2","question":"What is a Pivot Table in Excel? When would you use it?"},
            {"id":"esql_r_3","question":"What is the difference between WHERE and HAVING in SQL?"},
            {"id":"esql_r_4","question":"When would you use SQL instead of Excel for data analysis?"},
            {"id":"esql_r_5","question":"What is the difference between COUNT and COUNTIF in Excel?"},
        ],
        "coding": [
            {"id":"esql_c_1","question":"Write a SQL query to find all students with marks greater than 60, ordered by marks descending."},
            {"id":"esql_c_2","question":"Write the Excel formula to find the total sales from column B where column A equals 'North'."},
        ]
    },

    # ─────────────────────────────── POWER BI ─────────────────────────────
    "Power BI": {
        "mcq": [
            {"id":"pbi_mcq_1","question":"What language is used for data transformation in Power BI?","options":["SQL","Python","M (Power Query)","DAX"],"answer":"M (Power Query)"},
            {"id":"pbi_mcq_2","question":"What does DAX stand for?","options":["Data Access Exchange","Data Analysis Expressions","Dynamic Analytics Extension","None"],"answer":"Data Analysis Expressions"},
            {"id":"pbi_mcq_3","question":"What is a Slicer in Power BI?","options":["A data cleaning tool","A visual filter control","A DAX function","A report type"],"answer":"A visual filter control"},
            {"id":"pbi_mcq_4","question":"What is a calculated column in Power BI?","options":["Computed during query refresh","Added using DAX formula","Imported from SQL","Visually formatted column"],"answer":"Added using DAX formula"},
            {"id":"pbi_mcq_5","question":"Which type of relationship is most common in Power BI?","options":["Many-to-many","One-to-one","One-to-many","Zero-to-one"],"answer":"One-to-many"},
            {"id":"pbi_mcq_6","question":"What is the Star Schema?","options":["A chart type","A data model with fact and dimension tables","A Power Query step","A DAX pattern"],"answer":"A data model with fact and dimension tables"},
            {"id":"pbi_mcq_7","question":"What is Power BI Desktop used for?","options":["Online sharing only","Creating reports and dashboards","Database management","Writing Python code"],"answer":"Creating reports and dashboards"},
            {"id":"pbi_mcq_8","question":"Which DAX function calculates year-to-date totals?","options":["SUMX()","CALCULATE()","TOTALYTD()","RELATED()"],"answer":"TOTALYTD()"},
            {"id":"pbi_mcq_9","question":"What is a measure in Power BI?","options":["A column in a table","A calculation defined in DAX","A chart type","A filter"],"answer":"A calculation defined in DAX"},
            {"id":"pbi_mcq_10","question":"What file format does Power BI Desktop save as?","options":[".xlsx",".pbix",".csv",".pdf"],"answer":".pbix"},
        ],
        "reasoning": [
            {"id":"pbi_r_1","question":"What is the difference between a measure and a calculated column in Power BI?"},
            {"id":"pbi_r_2","question":"What is Power Query used for in Power BI?"},
            {"id":"pbi_r_3","question":"What is a relationship in Power BI data model?"},
            {"id":"pbi_r_4","question":"What is the purpose of a dashboard in Power BI?"},
            {"id":"pbi_r_5","question":"What is DAX and why is it used in Power BI?"},
        ],
        "coding": [
            {"id":"pbi_c_1","question":"Write a DAX measure to calculate Total Sales: Total Sales = SUM(Sales[Amount])"},
            {"id":"pbi_c_2","question":"Write a DAX measure to calculate the percentage of total: Sales % = DIVIDE([Total Sales], CALCULATE([Total Sales], ALL(Sales)))"},
        ]
    },

    # ──────────────────────── EXCEL + SQL + POWER BI ──────────────────────
    "Excel + SQL + Power BI": {
        "mcq": [
            {"id":"esp_mcq_1","question":"Which tool is best for interactive dashboards?","options":["Excel","SQL","Power BI","Notepad"],"answer":"Power BI"},
            {"id":"esp_mcq_2","question":"What does ETL stand for?","options":["Extract Transform Load","Edit Transfer Launch","Execute Track Log","Export Transfer Link"],"answer":"Extract Transform Load"},
            {"id":"esp_mcq_3","question":"What is a fact table in data warehousing?","options":["Table with business metrics","Table with reference data","Table with user info","Largest table"],"answer":"Table with business metrics"},
            {"id":"esp_mcq_4","question":"Which SQL function joins two strings?","options":["MERGE()","JOIN()","CONCAT()","COMBINE()"],"answer":"CONCAT()"},
            {"id":"esp_mcq_5","question":"What is a KPI?","options":["Key Performance Indicator","Key Process Input","Known Processing Information","None"],"answer":"Key Performance Indicator"},
            {"id":"esp_mcq_6","question":"Which Excel feature imports data from a database?","options":["Power Pivot","VLOOKUP","Get & Transform","Solver"],"answer":"Get & Transform"},
            {"id":"esp_mcq_7","question":"What is data granularity?","options":["Data quality measure","Level of detail in data","Storage format","Number of sources"],"answer":"Level of detail in data"},
            {"id":"esp_mcq_8","question":"Which SQL JOIN returns only matching rows?","options":["LEFT JOIN","RIGHT JOIN","INNER JOIN","FULL JOIN"],"answer":"INNER JOIN"},
            {"id":"esp_mcq_9","question":"What is a dimension table in data warehousing?","options":["Contains measures","Contains descriptive attributes","Contains raw data","Contains logs"],"answer":"Contains descriptive attributes"},
            {"id":"esp_mcq_10","question":"What is Power BI's query language called?","options":["SQL","DAX","M","Python"],"answer":"M"},
        ],
        "reasoning": [
            {"id":"esp_r_1","question":"What is the role of Excel, SQL, and Power BI in a data analytics workflow?"},
            {"id":"esp_r_2","question":"What is ETL and why is it important in analytics?"},
            {"id":"esp_r_3","question":"What is the difference between a fact table and a dimension table?"},
            {"id":"esp_r_4","question":"When would you use Power BI instead of Excel for reporting?"},
            {"id":"esp_r_5","question":"What is data warehousing?"},
        ],
        "coding": [
            {"id":"esp_c_1","question":"Write a SQL query to find total sales per region from a Sales table with columns: region, product, amount."},
            {"id":"esp_c_2","question":"Write a DAX measure to calculate sales for the previous year using SAMEPERIODLASTYEAR."},
        ]
    },

    # ──────────────────────────────── UI/UX ───────────────────────────────
    "UI/UX": {
        "mcq": [
            {"id":"uiux_mcq_1","question":"What does UX stand for?","options":["User Experience","User Extension","Unified Exchange","User Execution"],"answer":"User Experience"},
            {"id":"uiux_mcq_2","question":"What is a wireframe?","options":["Final visual design","Low-fidelity structural layout","Coding framework","Color scheme"],"answer":"Low-fidelity structural layout"},
            {"id":"uiux_mcq_3","question":"What is a prototype?","options":["Final product","Working simulation of a design","A database model","A color palette"],"answer":"Working simulation of a design"},
            {"id":"uiux_mcq_4","question":"What does UI stand for?","options":["User Interface","User Integration","Unified Input","User Interaction"],"answer":"User Interface"},
            {"id":"uiux_mcq_5","question":"Which tool is commonly used for UI design?","options":["Eclipse","Figma","MATLAB","Postman"],"answer":"Figma"},
            {"id":"uiux_mcq_6","question":"What is a user persona?","options":["A fake user account","A fictional representation of target users","A UI animation","An authentication method"],"answer":"A fictional representation of target users"},
            {"id":"uiux_mcq_7","question":"What is A/B testing?","options":["Comparing two design versions","Testing Android and iOS","A JavaScript test","Accessibility testing"],"answer":"Comparing two design versions"},
            {"id":"uiux_mcq_8","question":"What does WCAG stand for?","options":["Web Content Accessibility Guidelines","World Content Graphics","Web Component Architecture","None"],"answer":"Web Content Accessibility Guidelines"},
            {"id":"uiux_mcq_9","question":"What is a design system?","options":["A Figma plugin","Reusable components with guidelines","A prototyping tool","A research method"],"answer":"Reusable components with guidelines"},
            {"id":"uiux_mcq_10","question":"What is the F-pattern in UI design?","options":["A CSS layout","How users scan web pages","A Figma shortcut","A typography rule"],"answer":"How users scan web pages"},
        ],
        "reasoning": [
            {"id":"uiux_r_1","question":"What is the difference between UI and UX design?"},
            {"id":"uiux_r_2","question":"What is a wireframe and why is it made before designing?"},
            {"id":"uiux_r_3","question":"What is usability in UX design?"},
            {"id":"uiux_r_4","question":"What is user research and why is it important?"},
            {"id":"uiux_r_5","question":"What is the purpose of prototyping in the design process?"},
        ],
        "coding": [
            {"id":"uiux_c_1","question":"Describe the steps you would follow to design a login screen in Figma (wireframe to prototype)."},
            {"id":"uiux_c_2","question":"Write HTML and CSS for a simple login form with username and password fields and a submit button."},
        ]
    },

    # ─────────────────────────── DIGITAL MARKETING ────────────────────────
    "Digital Marketing": {
        "mcq": [
            {"id":"dm_mcq_1","question":"What does SEO stand for?","options":["Social Engine Operations","Search Engine Optimization","Site Encoding Output","None"],"answer":"Search Engine Optimization"},
            {"id":"dm_mcq_2","question":"What does CTR stand for?","options":["Click-Through Rate","Customer Transaction Ratio","Content Transfer Rate","None"],"answer":"Click-Through Rate"},
            {"id":"dm_mcq_3","question":"Which Google tool is used for website analytics?","options":["Google Ads","Google Analytics","Google Search Console","Google Maps"],"answer":"Google Analytics"},
            {"id":"dm_mcq_4","question":"What is CPC?","options":["Cost Per Click","Customer Purchase Count","Content Per Campaign","None"],"answer":"Cost Per Click"},
            {"id":"dm_mcq_5","question":"What is a landing page?","options":["Homepage of a website","Dedicated page for a campaign","Last page visited","404 error page"],"answer":"Dedicated page for a campaign"},
            {"id":"dm_mcq_6","question":"What is email marketing?","options":["Sending emails manually","Promoting products via email","Email server management","Spam emails"],"answer":"Promoting products via email"},
            {"id":"dm_mcq_7","question":"What does ROI stand for?","options":["Return on Investment","Rate of Income","Revenue of Industry","None"],"answer":"Return on Investment"},
            {"id":"dm_mcq_8","question":"What is remarketing?","options":["Re-branding","Showing ads to previous visitors","Marketing via email","Running same ad twice"],"answer":"Showing ads to previous visitors"},
            {"id":"dm_mcq_9","question":"What is social media marketing?","options":["Using social platforms for promotion","Building social apps","Managing servers","Creating databases"],"answer":"Using social platforms for promotion"},
            {"id":"dm_mcq_10","question":"What does ROAS stand for?","options":["Return On Advertising Spend","Rate Of Audience Scale","Revenue Over Ad Scope","None"],"answer":"Return On Advertising Spend"},
        ],
        "reasoning": [
            {"id":"dm_r_1","question":"What is the difference between organic and paid marketing?"},
            {"id":"dm_r_2","question":"What is SEO and why is it important?"},
            {"id":"dm_r_3","question":"What is a target audience and why does it matter?"},
            {"id":"dm_r_4","question":"What is content marketing?"},
            {"id":"dm_r_5","question":"What is the difference between impressions and clicks in digital marketing?"},
        ],
        "coding": [
            {"id":"dm_c_1","question":"Write 5 important SEO meta tags that should be included in an HTML page's <head> section."},
            {"id":"dm_c_2","question":"Write a simple HTML email template with a header, a promotional message, and a 'Click Here' button."},
        ]
    },

    # ─────────────────────────────── DATA SCIENCE ─────────────────────────
    "Data Science": {
        "mcq": [
            {"id":"ds_mcq_1","question":"What does EDA stand for?","options":["Extended Data Analysis","Exploratory Data Analysis","External Data Aggregation","None"],"answer":"Exploratory Data Analysis"},
            {"id":"ds_mcq_2","question":"Which library is used for data manipulation in Python?","options":["NumPy","Pandas","Matplotlib","Scikit-learn"],"answer":"Pandas"},
            {"id":"ds_mcq_3","question":"What is overfitting?","options":["Model trains too slowly","Model performs well on training but poorly on new data","Model has too many features","Accuracy above 99%"],"answer":"Model performs well on training but poorly on new data"},
            {"id":"ds_mcq_4","question":"What type of problem is predicting house prices?","options":["Classification","Clustering","Regression","Reinforcement"],"answer":"Regression"},
            {"id":"ds_mcq_5","question":"What is the purpose of train-test split?","options":["Speed up training","Evaluate model on unseen data","Reduce overfitting","Handle missing values"],"answer":"Evaluate model on unseen data"},
            {"id":"ds_mcq_6","question":"Which metric evaluates a regression model?","options":["Accuracy","F1-Score","RMSE","AUC-ROC"],"answer":"RMSE"},
            {"id":"ds_mcq_7","question":"What is a correlation coefficient?","options":["Model accuracy","Relationship between variables","Regression slope","Number of features"],"answer":"Relationship between variables"},
            {"id":"ds_mcq_8","question":"Which algorithm is used for classification?","options":["Linear Regression","K-Means","Logistic Regression","PCA"],"answer":"Logistic Regression"},
            {"id":"ds_mcq_9","question":"What is feature scaling?","options":["Reduce dataset size","Bring features to same scale","Remove outliers","Encode categorical data"],"answer":"Bring features to same scale"},
            {"id":"ds_mcq_10","question":"What does PCA stand for?","options":["Primary Component Analysis","Principal Component Analysis","Predictive Component Algorithm","None"],"answer":"Principal Component Analysis"},
        ],
        "reasoning": [
            {"id":"ds_r_1","question":"What is data science? Name three areas it is used in."},
            {"id":"ds_r_2","question":"What is the difference between supervised and unsupervised learning?"},
            {"id":"ds_r_3","question":"What is a missing value in a dataset? How do you handle it?"},
            {"id":"ds_r_4","question":"What is the difference between classification and regression?"},
            {"id":"ds_r_5","question":"What is data visualization and why is it important?"},
        ],
        "coding": [
            {"id":"ds_c_1","question":"Write Python code using pandas to read a CSV file 'data.csv', check for missing values, and fill them with 0."},
            {"id":"ds_c_2","question":"Write Python code using matplotlib to plot a simple bar chart showing marks of 3 students: Ram=80, Sam=65, Raj=90."},
        ]
    },

    # ──────────────────────── PYTHON + DATA SCIENCE ───────────────────────
    "Python + Data Science": {
        "mcq": [
            {"id":"pds_mcq_1","question":"Which Python library is used for numerical computing?","options":["Pandas","NumPy","Matplotlib","Seaborn"],"answer":"NumPy"},
            {"id":"pds_mcq_2","question":"What does np.array() create?","options":["A list","A NumPy array","A DataFrame","A dictionary"],"answer":"A NumPy array"},
            {"id":"pds_mcq_3","question":"What does df.isnull().sum() return?","options":["Total rows","Null count per column","Sum of all values","Column count"],"answer":"Null count per column"},
            {"id":"pds_mcq_4","question":"Which matplotlib function creates a scatter plot?","options":["plt.bar()","plt.line()","plt.scatter()","plt.pie()"],"answer":"plt.scatter()"},
            {"id":"pds_mcq_5","question":"What does train_test_split do?","options":["Trains the model","Splits data into training and testing","Cleans data","Scales features"],"answer":"Splits data into training and testing"},
            {"id":"pds_mcq_6","question":"What is StandardScaler used for?","options":["Scale values to [0,1]","Standardize features mean=0 std=1","Remove outliers","Encode categories"],"answer":"Standardize features mean=0 std=1"},
            {"id":"pds_mcq_7","question":"What does df.merge() do?","options":["Append rows","Combine DataFrames on common keys","Split DataFrame","Sort columns"],"answer":"Combine DataFrames on common keys"},
            {"id":"pds_mcq_8","question":"What is one-hot encoding used for?","options":["Normalize numerical data","Convert categorical to binary columns","Remove missing values","Reduce dimensions"],"answer":"Convert categorical to binary columns"},
            {"id":"pds_mcq_9","question":"Which library provides machine learning algorithms in Python?","options":["NumPy","Pandas","Scikit-learn","Matplotlib"],"answer":"Scikit-learn"},
            {"id":"pds_mcq_10","question":"What does plt.show() do in matplotlib?","options":["Saves the chart","Displays the chart","Closes the chart","Clears the chart"],"answer":"Displays the chart"},
        ],
        "reasoning": [
            {"id":"pds_r_1","question":"What is the difference between NumPy arrays and Python lists?"},
            {"id":"pds_r_2","question":"What is a pandas DataFrame and how is it different from a dictionary?"},
            {"id":"pds_r_3","question":"What is the purpose of matplotlib in data science?"},
            {"id":"pds_r_4","question":"What is model training in machine learning?"},
            {"id":"pds_r_5","question":"What is the difference between fit() and predict() in scikit-learn?"},
        ],
        "coding": [
            {"id":"pds_c_1","question":"Write Python code to create a NumPy array of numbers 1 to 5 and print its shape and sum."},
            {"id":"pds_c_2","question":"Write Python code using scikit-learn to split a dataset X and y into 80% training and 20% testing sets."},
        ]
    },

    # ──────────────────────────────────── AI ──────────────────────────────
    "AI": {
        "mcq": [
            {"id":"ai_mcq_1","question":"What is Artificial Intelligence?","options":["A type of database","Machines simulating human intelligence","A network protocol","A Python library"],"answer":"Machines simulating human intelligence"},
            {"id":"ai_mcq_2","question":"What does NLP stand for?","options":["Natural Language Processing","Network Layer Protocol","Neural Learning Platform","None"],"answer":"Natural Language Processing"},
            {"id":"ai_mcq_3","question":"What is a neural network?","options":["A type of database","A system inspired by the human brain","A network security protocol","A Python library"],"answer":"A system inspired by the human brain"},
            {"id":"ai_mcq_4","question":"Which library is used for deep learning in Python?","options":["Scikit-learn","TensorFlow/Keras","Pandas","NumPy"],"answer":"TensorFlow/Keras"},
            {"id":"ai_mcq_5","question":"What is machine learning?","options":["Machines following fixed rules","Systems that learn from data","A type of hardware","A programming language"],"answer":"Systems that learn from data"},
            {"id":"ai_mcq_6","question":"What is supervised learning?","options":["Learning without labels","Learning with labeled data","Reinforcement learning","Unsupervised learning"],"answer":"Learning with labeled data"},
            {"id":"ai_mcq_7","question":"What is an activation function?","options":["A training algorithm","Introduces non-linearity in neural networks","A data step","The learning rate"],"answer":"Introduces non-linearity in neural networks"},
            {"id":"ai_mcq_8","question":"What is transfer learning?","options":["Moving models between computers","Using pre-trained model for new task","Transferring data","An optimization technique"],"answer":"Using pre-trained model for new task"},
            {"id":"ai_mcq_9","question":"What is the purpose of dropout in neural networks?","options":["Speed up training","Prevent overfitting","Reduce model size","Initialize weights"],"answer":"Prevent overfitting"},
            {"id":"ai_mcq_10","question":"What does CNN stand for?","options":["Convolutional Neural Network","Connected Node Network","Computed Neural Node","None"],"answer":"Convolutional Neural Network"},
        ],
        "reasoning": [
            {"id":"ai_r_1","question":"What is the difference between AI, Machine Learning, and Deep Learning?"},
            {"id":"ai_r_2","question":"What is training data and why is it important in AI?"},
            {"id":"ai_r_3","question":"What is the difference between supervised and unsupervised learning?"},
            {"id":"ai_r_4","question":"What is a neural network? Explain in simple terms."},
            {"id":"ai_r_5","question":"Name three real-world applications of Artificial Intelligence."},
        ],
        "coding": [
            {"id":"ai_c_1","question":"Write Python code using scikit-learn to train a simple Linear Regression model on sample data and print the prediction for input value 5."},
            {"id":"ai_c_2","question":"Write Python code to create a simple neural network with one hidden layer using Keras (Sequential model, Dense layers)."},
        ]
    },

    # ─────────────────────────── PYTHON + DS + ML ─────────────────────────
    "Python + DS + ML": {
        "mcq": [
            {"id":"pdsml_mcq_1","question":"What is the difference between ML and Deep Learning?","options":["No difference","DL uses multi-layer neural networks; ML is broader","ML uses more data","DL is only for images"],"answer":"DL uses multi-layer neural networks; ML is broader"},
            {"id":"pdsml_mcq_2","question":"Which algorithm is used for unsupervised clustering?","options":["Linear Regression","Decision Tree","K-Means","Logistic Regression"],"answer":"K-Means"},
            {"id":"pdsml_mcq_3","question":"What is gradient descent?","options":["A data step","Algorithm to minimize loss function","A neural network type","A feature selection method"],"answer":"Algorithm to minimize loss function"},
            {"id":"pdsml_mcq_4","question":"What is ensemble learning?","options":["Training one model","Combining multiple models","Using music data","Ensembles of datasets"],"answer":"Combining multiple models"},
            {"id":"pdsml_mcq_5","question":"What is regularization in ML?","options":["Speed up training","Prevent overfitting by adding penalty","Increase accuracy","Clean data"],"answer":"Prevent overfitting by adding penalty"},
            {"id":"pdsml_mcq_6","question":"Which metric is used for imbalanced classification?","options":["Accuracy","MSE","F1-Score","R-squared"],"answer":"F1-Score"},
            {"id":"pdsml_mcq_7","question":"What is the purpose of a confusion matrix?","options":["Visualize training loss","Show TP FP TN FN breakdown","Display correlations","Summarize statistics"],"answer":"Show TP FP TN FN breakdown"},
            {"id":"pdsml_mcq_8","question":"What does LSTM stand for?","options":["Long Short-Term Memory","Large Scale Training Model","Linear Statistical Transfer","None"],"answer":"Long Short-Term Memory"},
            {"id":"pdsml_mcq_9","question":"What is hyperparameter tuning?","options":["Adjusting weights during training","Finding best settings before training","Reducing dataset","Scaling features"],"answer":"Finding best settings before training"},
            {"id":"pdsml_mcq_10","question":"Which Python library provides Random Forest?","options":["NumPy","Pandas","Scikit-learn","Matplotlib"],"answer":"Scikit-learn"},
        ],
        "reasoning": [
            {"id":"pdsml_r_1","question":"What is the difference between training accuracy and test accuracy?"},
            {"id":"pdsml_r_2","question":"What is a Decision Tree in machine learning?"},
            {"id":"pdsml_r_3","question":"What is K-Means clustering? How does it work?"},
            {"id":"pdsml_r_4","question":"What is the purpose of cross-validation?"},
            {"id":"pdsml_r_5","question":"What is the difference between precision and recall?"},
        ],
        "coding": [
            {"id":"pdsml_c_1","question":"Write Python code to train a Decision Tree classifier using scikit-learn on the iris dataset and print the accuracy score."},
            {"id":"pdsml_c_2","question":"Write Python code to apply K-Means clustering with 3 clusters on a sample dataset and print the cluster labels."},
        ]
    },
}
