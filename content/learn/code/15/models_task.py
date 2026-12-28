class Project(Model):
    id = fields.IntField(primary_key=True)
    name = fields.CharField(max_length=120)

    class Meta:
        table = "projects"


class Task(Model):
    id = fields.IntField(primary_key=True)
    project = fields.ForeignKeyField("models.Project", related_name="tasks", on_delete=fields.CASCADE)
    title = fields.CharField(max_length=200)
    done = fields.BooleanField(default=False)

    class Meta:
        table = "tasks"
