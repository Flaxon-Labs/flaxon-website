class Task(Model):
    id = fields.IntField(primary_key=True)
    title = fields.CharField(max_length=200)
    done = fields.BooleanField(default=False)

    class Meta:
        table = "tasks"
