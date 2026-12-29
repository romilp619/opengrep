# ruleid: nested-metavariable-pattern-generic
cursor.execute("DROP TABLE users")
# ok: nested-metavariable-pattern-generic
cursor.execute("SELECT * FROM users")
