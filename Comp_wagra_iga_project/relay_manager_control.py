import json
import os
import random

BASE_DIR = '/home/pokazii/mysite/Comp_wagra_iga_project'
DATA_DIR = os.path.join(BASE_DIR, 'data')

def get_seeds_file(group_id):
    # 実験群のファイルと混ざらないよう別名にする
    return os.path.join(DATA_DIR, f'control_log_group{group_id}.json')

def load_seeds(group_id):
    filepath = get_seeds_file(group_id)
    if not os.path.exists(filepath) or os.stat(filepath).st_size == 0:
        return []
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except:
        return []

def save_best_genes(group_id, genes_list):
    # 記録だけする（次の人には渡さない）。20件で切り捨てない
    filepath = get_seeds_file(group_id)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    log = load_seeds(group_id)
    log.extend(genes_list)
    with open(filepath, 'w') as f:
        json.dump(log, f)

def get_initial_population(group_id, group_user_id):
    # 何人目かに関係なく、毎回9個すべてランダム
    population = []
    while len(population) < 9:
        gene = "".join(str(random.randint(0, 1)) for _ in range(19))
        if gene not in population:
            population.append(gene)
    return population
