import random

def mutate_gene(gene):
    """Takes a 19-bit string and flips a random bit to alter it."""
    gene_list = list(gene)
    mutation_index = random.randint(0, len(gene_list) - 1)

    if gene_list[mutation_index] == '1':
        gene_list[mutation_index] = '0'
    else:
        gene_list[mutation_index] = '1'

    return "".join(gene_list)

def crossover(parent1, parent2):
    """Single-point crossover for 19-bit strings."""
    crossover_point = random.randint(1, 18)
    child = parent1[:crossover_point] + parent2[crossover_point:]
    return child


def repair_gene(gene):
    """
    遺伝子を受け取り、柄の部分（10〜14文字目）が20以上だったら、
    0〜19になるまでその5文字だけを引き直し（再生成）して返す関数
    """
    bg_fg = gene[:10]       # 背景色と前景色 (0〜9桁目)
    pattern = gene[10:15]   # 柄 (10〜14桁目)
    rot_scale = gene[15:]   # 回転とスケール (15〜18桁目)

    pt_val = int(pattern, 2)

    # 柄の値が20以上（20〜31）だったら、0〜19が出るまで引き直し！
    while pt_val >= 20:
        pattern = "".join(random.choice(['0', '1']) for _ in range(5))
        pt_val = int(pattern, 2)

    # 修復した遺伝子をくっつけて返す
    return bg_fg + pattern + rot_scale

def create_one_child(population, scaled_fitness):
    """Selects parents and creates exactly one child individual."""
    total_fitness = sum(scaled_fitness)

    # Selection
    if total_fitness > 0:
        parents = random.choices(population, weights=scaled_fitness, k=2)
    else:
        parents = random.choices(population, k=2)

    # Crossover
    child = crossover(parents[0], parents[1])

    # Mutation (15% chance)
    if random.random() < 0.15:
        child = mutate_gene(child)

    return repair_gene(child)

