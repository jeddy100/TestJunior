class Task:
    def __init__(self, name, project, priority,is_blocked=False, block_reason=None):
        self.name = name
        self.project = project
        self.priority = priority # 1 = haute, 3 = basse
        self.is_blocked = is_blocked
        self.block_reason = block_reason if is_blocked else None

    def filterTask(tasks):
        filtered_tasks = [ task for task in tasks if not task.is_blocked ]
        filtered_tasks.sort(key=lambda x: (x.priority, x.name))
        return filtered_tasks
    
    def mark_blocked(self, reason):
        reason = reason.strip()
        if reason:
            self.is_blocked = True
            self.block_reason = reason
        else:
            raise ValueError("Block reason cannot be empty or whitespace.")
        
    
tasks = [Task("Tache1", "ProjetA", 1), 
                Task("Tache2", "ProjetB", 3), 
                Task("Tache3", "ProjetC", 2, is_blocked=True),
                Task("132he3", "ProjetC", 2, is_blocked=True),
                Task("432Tache3", "ProjetC", 2, is_blocked=False),
                Task("T43ache3", "ProjetC", 1, is_blocked=False),
                Task("terTache3", "ProjetC", 1, is_blocked=True),
                Task("hyTache3", "ProjetC", 3, is_blocked=True),
                Task("hgngTache3", "ProjetC", 3, is_blocked=False),
                Task("bfTache3", "ProjetC", 2, is_blocked=True),
                Task("dsTache3", "ProjetC", 2, is_blocked=True),
                Task("kuTache3", "ProjetC", 1, is_blocked=True)]

filtered_tasks = Task.filterTask(tasks)

# testttttttt
# for task in tasks:
    # print(f"Task: {task.name}, Project: {task.project}, Priority: {task.priority}")

print("======")
task1 = Task("Tache4", "ProjetD", 2)
task2 = Task("Tache5", "ProjetD", 1)
task3 = Task("Tache6", "ProjetD", 3)

try:
    print("===test Blocked Task")
    task1.mark_blocked("Waiting for client feedback")
    print(f"Task: {task1.name}, Is Blocked: {task1.is_blocked}, Block Reason: {task1.block_reason}")
except ValueError as e:
    print(e)

try:    
    print("===test Blocked Task with empty reason")
    task2.mark_blocked("")
    print(f"Task: {task2.name}, Is Blocked: {task2.is_blocked}, Block Reason: {task2.block_reason}")
except ValueError as e:
    print(e)
    print(f"Task: {task2.name}, Is Blocked: {task2.is_blocked}, Block Reason: {task2.block_reason}")


try:    
    print("===test Blocked Task with many spaces as reason")
    task3.mark_blocked("    ")
    print(f"Task: {task3.name}, Is Blocked: {task3.is_blocked}, Block Reason: {task3.block_reason}")
except ValueError as e:
    print(e)
    print(f"Task: {task3.name}, Is Blocked: {task3.is_blocked}, Block Reason: {task3.block_reason}")
