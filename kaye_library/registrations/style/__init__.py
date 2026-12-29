"""
kaye_library.registrations.style.__init__.py

the Style feature group: registrations plus its corpus sources,
``style.md``, ``letter-case.md`` and ``prose.md``, all under the
``Style Guide`` root
"""

# (node path, file), in registration order
CORPUS_SOURCES = [
    ((), "style/style.md"),
    (("Style Guide",), "style/letter-case.md"),
    (("Style Guide",), "style/prose.md"),
]
