import time
from uuid import uuid4


class ExecutionTracker:

    def __init__(self):

        self.executions = {}

    def start_execution(self, input_text):

        execution_id = str(uuid4())

        execution = {
            "execution_id": execution_id,
            "input_text": input_text,
            "status": "running",
            "output_text": None,
            "total_tokens": 0,
            "total_cost": 0.0,
            "start_time": time.time(),
            "steps": []
        }

        self.executions[execution_id] = execution

        return execution

    def complete_execution(self, execution_id, output_text):

        execution = self.executions[execution_id]

        execution["status"] = "completed"
        execution["output_text"] = output_text

        execution["duration_ms"] = (
            time.time() - execution["start_time"]
        ) * 1000

        return execution

    def get_all_executions(self):

        return [
            {
                key: value
                for key, value in execution.items()
                if key != "start_time"
            }
            for execution in self.executions.values()
        ]

    def get_execution(self, execution_id):

        execution = self.executions.get(execution_id)

        if execution is None:
            return None

        return {
            key: value
            for key, value in execution.items()
            if key != "start_time"
        }
    
    def get_execution_summary(self):

        executions = list(self.executions.values())

        total = len(executions)

        completed = sum(
            1 for execution in executions
            if execution["status"] == "completed"
        )

        failed = sum(
            1 for execution in executions
            if execution["status"] == "failed"
        )

        durations = [
            execution.get("duration_ms", 0)
            for execution in executions
        ]

        average_duration = (
            sum(durations) / len(durations)
            if durations else 0
        )

        return {
            "total_executions": total,
            "completed_executions": completed,
            "failed_executions": failed,
            "average_duration_ms": round(average_duration, 2)
        }
    
    def record_step(self, execution_id, step_name, status):

        execution = self.executions[execution_id]

        step = {
            "step_number": len(execution["steps"]) + 1,
            "step_name": step_name,
            "status": status,
            "timestamp": time.time()
        }

        execution["steps"].append(step)

        return step