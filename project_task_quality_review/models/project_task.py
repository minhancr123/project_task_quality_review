from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class ProjectTask(models.Model):
    _inherit = "project.task"

    is_done = fields.Boolean(string="Quality review passed", default=False)
    quality_inspected_date = fields.Datetime(string="Quality Inspected Date", readonly=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            stage_id = vals.get("stage_id")
            if stage_id:
                stage = self.env["project.task.type"].browse(stage_id)
                if self._is_done_stage(stage) and not vals.get("is_done"):
                    raise ValidationError(
                        _("A task can only be moved to Done after quality review is passed.")
                    )
        tasks = super().create(vals_list)
        tasks._auto_assign_inspector_on_ready_for_review()
        return tasks

    def write(self, vals):
        if "stage_id" in vals:
            new_stage = self.env["project.task.type"].browse(vals["stage_id"])
            if self._is_done_stage(new_stage):
                for task in self:
                    will_be_review_done = vals.get("is_done", task.is_done)
                    if not will_be_review_done:
                        raise ValidationError(
                            _(
                                "A task can only be moved to Done after quality review is passed."
                            )
                        )
        result = super().write(vals)
        if "stage_id" in vals:
            self._auto_assign_inspector_on_ready_for_review()
        return result

    def action_mark_review_passed(self):
        self.ensure_one()
        self.write(
            {
                "is_done": True,
                "quality_inspected_date": fields.Datetime.now(),
            }
        )
        return True

    def _auto_assign_inspector_on_ready_for_review(self):
        for task in self:
            if not task.stage_id or not task.project_id:
                continue
            if not task._is_ready_for_review_stage(task.stage_id):
                continue
            inspector = task.project_id.quality_inspector_id
            if inspector and inspector not in task.user_ids:
                task.write({"user_ids": [(4, inspector.id)]})

    def _is_ready_for_review_stage(self, stage):
        return (stage.name or "").strip().lower() == "ready for review"

    def _is_done_stage(self, stage):
        return (stage.name or "").strip().lower() == "done"
