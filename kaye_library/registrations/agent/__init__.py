"""
kaye_library.registrations.agent.__init__.py

the Agentic feature group: registrations plus its corpus sources,
``agent.md``, ``suite.md``, ``plan-for-suite.md`` and
``plan-for-suite-execution.md``
"""

# (node path, file), in registration order
CORPUS_SOURCES = [
    ((), "agent/agent.md"),
    (("Agentic",), "agent/suite.md"),
    (("Agentic",), "agent/plan-for-suite.md"),
    (("Agentic", "Plan for Suite"), "agent/plan-for-suite-execution.md"),
]
