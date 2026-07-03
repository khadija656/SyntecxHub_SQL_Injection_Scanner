from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>SyntecxHub SQL Injection Demo</h1>

    <form action="/login" method="GET">
        <label>Username:</label><br>
        <input type="text" name="username">
        <br><br>
        <input type="submit" value="Login">
    </form>

    <hr>

    <p>Test User:</p>

    <ul>
        <li>admin</li>
        <li>john</li>
        <li>alice</li>
    </ul>
    """

@app.route("/login")
def login():

    username = request.args.get("username", "")

    connection = sqlite3.connect("database.db")

    cursor = connection.cursor()

    query = f"SELECT * FROM users WHERE username = '{username}'"

    print("\n================================")
    print("Executing Query:")
    print(query)
    print("================================\n")

    try:

        cursor.execute(query)

        result = cursor.fetchall()

        if result:

            return f"""
            <h2 style="color:green;">Login Successful</h2>

            <p>Welcome!</p>

            <h3>Executed Query</h3>

            <pre>{query}</pre>
            """

        else:

            return f"""
            <h2 style="color:red;">Login Failed</h2>

            <pre>{query}</pre>
            """

    except Exception as e:

        return f"""
        <h2 style="color:red;">SQL Error Detected</h2>

        <h3>Error</h3>

        <pre>{e}</pre>

        <h3>Executed Query</h3>

        <pre>{query}</pre>
        """

    finally:

        connection.close()


if __name__ == "__main__":
    app.run(debug=True)