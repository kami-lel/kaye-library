"""
kaye_library.registrations.documentation.__init__.py

the Documentation feature group: registrations plus its corpus sources,
``agents-writer.md`` declaring the ``Documentation`` root, then
``doc-writer.md``, ``repo-writers.md``, and ``history-writers.md``
"""

# (node path, file), in registration order
CORPUS_SOURCES = [
    ((), "documentation/agents-writer.md"),
    (("Documentation",), "documentation/doc-writer.md"),
    (("Documentation",), "documentation/repo-writers.md"),
    (("Documentation",), "documentation/history-writers.md"),
]
