{
    "name": "Project Task Quality Review",
    "version": "19.0.1.0.0",
    "summary": "Adds a QA review workflow for project tasks",
    "description": """
Implements a task quality review flow with a project-level quality inspector.
""",
    "category": "Project",
    "author": "Your Name",
    "license": "LGPL-3",
    "depends": ["project"],
    "data": [
        "views/project_project_views.xml",
        "views/project_task_views.xml",
    ],
    "installable": True,
    "application": False,
}
