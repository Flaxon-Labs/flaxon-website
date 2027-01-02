# Lesson 26: Actions and metric cards

## What you will build
A **Mark done** button and two cards on the dashboard.

## New words
- **Action**: something staff do to selected rows.
- **Metric**: a number or chart computed from your data.

## Code
Create `dashboard.py`:

```python
@@file dashboard.py@@
```

In `app.py`, add `from dashboard import setup_dashboard`, and directly under `dashboard = configure_admin(app)` add:

```python
    setup_dashboard(dashboard)
```

## Run it
Restart. The dashboard shows the cards. On **Tasks**, tick rows, choose **Mark done** and click **Apply**.

![The Admin dashboard with two metric cards](../../assets/images/learn/admin-dashboard.png)

Cards cover the last 30 days unless you choose another range.

## If it breaks
- **`Unknown filter param 'created_at__gte'` on the dashboard.** Metric cards need a date field. Add `created_at` to the model as in lesson 23, then migrate.
- **`no attribute 'register_action'`.** Register actions on the dashboard in `app.py`, not in `admin.py`.
- **No cards.** Check that `setup_dashboard` is called.

## Exercise
Add an action that marks tasks as **not** done.

<details markdown="1">
<summary>Show a solution</summary>

Copy `MarkDone`, change `name`, `label` and the update to `done=False`, and register it too.

</details>

## Recap
Models go in `admin.py`. Actions and metrics go on the dashboard.
