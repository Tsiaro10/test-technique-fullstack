class Task:
    def __init__(self, name, project, priority,is_blocked=False, block_reason=None):
        self.name = name
        self.project = project
        self.priority = priority # 1 = haute, 3 = basse
        self.is_blocked = is_blocked
        self.block_reason = block_reason

# 1 Fonction de filtrage et tri
def get_blocked_tasks(tasks):
    # filtrer les taches bloquers
    blocked_tasks = [task for task in tasks if task.is_blocked]

    # trier par priorite et par un nom
    blocked_tasks.sort(key=lambda t: (t.priority, t.name))

    return blocked_tasks

# 2 Méthode de mise à jour avec validation

def update_task_status(task, is_blocked, block_reason=None):
    if is_blocked and not block_reason:
        raise ValueError("Un motif de blocage doit être fourni si la tâche est bloquée.")
    
    task.is_blocked = is_blocked
    task.block_reason = block_reason if is_blocked else None

# exemple d'utilisation
task = [
    Task("Tâche 1", "Projet A", 1, True, "Dépendance non résolue"),
    Task("Tâche 2", "Projet B", 2, False),
    Task("Tâche 3", "Projet A", 3, True, "Attente de validation"),
]

blocked_tasks = get_blocked_tasks(task)
for t in blocked_tasks:
    print(f"{t.name} - {t.project} - Priorité: {t.priority} - Raison: {t.block_reason}")