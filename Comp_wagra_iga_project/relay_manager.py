import json
import os
import random

# ★追加：絶対パスの設定
BASE_DIR = '/home/pokazii/mysite/Comp_wagra_iga_project'
DATA_DIR = os.path.join(BASE_DIR, 'data')

# 【変更】グループごとのファイルパスを生成する関数（絶対パス化）
def get_seeds_file(group_id):
    return os.path.join(DATA_DIR, f'seeds_group{group_id}.json')

# 【変更】引数に group_id を追加し、指定されたグループのファイルを読み込むようにする
def load_seeds(group_id):
    filepath = get_seeds_file(group_id)
    if not os.path.exists(filepath) or os.stat(filepath).st_size == 0:
        return []
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except:
        return []

# 【変更】引数に group_id を追加し、指定されたグループのファイルに保存するようにする
def save_best_genes(group_id, genes_list):
    filepath = get_seeds_file(group_id)

    # dataディレクトリが存在しない場合は作成
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    seeds = load_seeds(group_id)
    seeds.extend(genes_list)

    if len(seeds) > 20:
        seeds = seeds[-20:]

    with open(filepath, 'w') as f:
        json.dump(seeds, f)

# 【変更】引数に group_id と group_user_id(そのグループの何人目か) を受け取るようにする
def get_initial_population(group_id, group_user_id):
    seeds = load_seeds(group_id)

    # ユーザーID（1〜10）に基づいてシードを取得
    seed_count = min(group_user_id - 1, len(seeds), 9)

    population = []
    if seed_count > 0:
        recent_seeds = seeds[-seed_count:]
        for gene in recent_seeds:
            if gene not in population:
                population.append(gene)

    while len(population) < 9:
        gene = "".join([str(random.randint(0, 1)) for _ in range(19)])
        if gene not in population:
            population.append(gene)

    return population