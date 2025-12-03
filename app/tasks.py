class TaskResult:
    def __init__(self, success: bool, data=None, message: str = ""):
        self.success = success
        self.data = data or {}
        self.message = message


class BaseTask:
    name: str

    def run(self, context: dict) -> TaskResult:
        raise NotImplementedError


class Task1Fetch(BaseTask):
    name = "task1"

    def run(self, context):
        return TaskResult(
            success=True,
            data={"numbers": [1, 2, 3]},
            message="Data fetched"
        )


class Task2Process(BaseTask):
    name = "task2"

    def run(self, context):
        nums = context.get("numbers")
        if not nums:
            return TaskResult(False, message="No data to process")

        processed = [n * 2 for n in nums]
        return TaskResult(
            success=True,
            data={"processed": processed},
            message="Data processed"
        )


class Task3Store(BaseTask):
    name = "task3"

    def run(self, context):
        return TaskResult(
            success=True,
            message="Data stored successfully"
        )
