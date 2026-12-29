"""
kaye_library.registrations.documentation.__init__.py

the Documentation feature group: registrations plus its corpus sources,
``agents-writer.md`` declaring the ``Documentation`` root, then
``doc-writer.md``, ``repo-writers.md``, ``history-writers.md``,
``create-maintain.md``, and ``upkeep.md``
"""

# (node path, file), in registration order
CORPUS_SOURCES = [
    ((), "documentation/agents-writer.md"),
    (("Documentation",), "documentation/doc-writer.md"),
    (("Documentation",), "documentation/repo-writers.md"),
    (("Documentation",), "documentation/history-writers.md"),
    (("Documentation",), "documentation/create-maintain.md"),
    (("Documentation",), "documentation/upkeep.md"),
]
