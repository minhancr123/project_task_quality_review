# project_task_quality_review

Custom Odoo 19 module that implements a Task Quality Review workflow:
- Project-level Quality Inspector assignment.
- Auto-assignment of inspector when a task reaches **Ready for Review**.
- QA approval button on task form.
- Server-side blocking of transition to **Done** unless quality review has passed.

## Repository URL

Set this to your public GitHub repository URL after pushing:

`https://github.com/minhancr123/project_task_quality_review`

## Module technical name

`project_task_quality_review`

## Requirements

- Odoo 19 source/installation
- `project` app installed

## Install in Odoo

1. Copy module folder into your addons path, for example:
   - `C:\odoo\custom_addons\project_task_quality_review`
2. Add/confirm addon path in your Odoo config.
3. Restart Odoo server.
4. Update apps list in Odoo UI.
5. Install **Project Task Quality Review** module.

## Optional CLI install

```bash
odoo-bin -d <database_name> -u project_task_quality_review --addons-path="<odoo_addons>,<custom_addons>"
```

## How to verify

1. Go to **Project** and open/create a project.
2. Set **Quality Inspector** on the project.
3. Move a task to stage **Ready for Review**.
4. Confirm the inspector is auto-added to task assignees.
5. Try moving task to **Done** before review: should raise ValidationError.
6. Click **Mark review passed**.
7. Move to **Done** again: now allowed.

## Notes

- Stage name checks are case-insensitive and expect exact names:
  - `Ready for Review`
  - `Done`
- Ensure these stages exist in your project pipeline.
