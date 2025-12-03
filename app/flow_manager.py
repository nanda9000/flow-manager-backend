from app.tasks import Task1Fetch, Task2Process, Task3Store

TASK_REGISTRY = {
    "task1": Task1Fetch(),
    "task2": Task2Process(),
    "task3": Task3Store(),
}


class FlowManager:
    def run(self, flow):
        current_task_name = flow.start_task
        context = {}
        logs = []

        while current_task_name != "end":
            task = TASK_REGISTRY.get(current_task_name)
            if not task:
                raise Exception(f"Task {current_task_name} not found")

            result = task.run(context)
            logs.append({
                "task": current_task_name,
                "success": result.success,
                "message": result.message
            })

            context.update(result.data)

            next_task = None
            for cond in flow.conditions:
                if cond.source_task == current_task_name:
                    if (cond.outcome == "success" and result.success) or \
                       (cond.outcome == "failure" and not result.success):
                        next_task = cond.target_task
                        break

            if not next_task:
                break

            current_task_name = next_task

        return {
            "status": "completed",
            "logs": logs
        }
