# ruleid: nested-metavariable-pattern-several
sink(foo(a) + foo(b))
# ok: nested-metavariable-pattern-several
sink(bar(a) + bar(b))
