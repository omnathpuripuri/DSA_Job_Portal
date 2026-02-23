@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        db = get_db()
        cur = db.cursor()
        cur.execute(
            "SELECT id FROM students WHERE email=? AND password=?",
            (email, password)
        )
        user = cur.fetchone()

        if user:
            session["user"] = user[0]
            return redirect("/dashboard")   # ← important

        else:
            return "Invalid login"

    return render_template("login.html")