from flaxon.admin.actions import BULK, Action, ActionResult
from flaxon.admin.metrics import Partition, Value

from models import Task


class MarkDone(Action):
    name = "mark_done"
    label = "Mark done"
    confirmation = "Mark the selected tasks as done?"
    scope = BULK

    async def handle(self, ids, params, context):
        changed = await Task.filter(id__in=[int(i) for i in ids]).update(done=True)
        return ActionResult.ok(f"{changed} tasks marked done")


def setup_dashboard(dashboard):
    dashboard.register_action(MarkDone(), model=Task)
    dashboard.register_metric(Value("Tasks", model=Task))
    dashboard.register_metric(Partition("Tasks by status", model=Task, field="done"))
