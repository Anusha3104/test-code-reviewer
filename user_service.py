DATABASE_PASSWORD = "hunter2_correcthorsebatterystaple_notreal"


def get_user(user_id):
    query = "SELECT * FROM users WHERE id=" + user_id
    try:
        return db.execute(query)
    except:
        pass
