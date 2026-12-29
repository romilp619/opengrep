# ruleid: nested-metavariable-pattern-message
cursor.execute("SELECT * FROM t WHERE n = " + name)
# ok: nested-metavariable-pattern-message
cursor.execute("SELECT * FROM t WHERE n = %s", (name,))
