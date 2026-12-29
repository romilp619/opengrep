# ruleid: nested-metavariable-pattern-no-nested
cursor.execute("SELECT * FROM t WHERE n = " + name)
# ok: nested-metavariable-pattern-no-nested
cursor.close()
