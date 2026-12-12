from flask import Flask, render_template, request, redirect, url_for, session
import time
import random
import os
import csv
import wagara_decoder
import genetic_engine
import relay_manager
import relay_manager_control  # コントロール群（継承なし）用
from data_recorder import IGADatabase
import threading
import json

assignment_lock = threading.Lock()
TIMEOUT_SEC = 15* 60

# 絶対パスで保存先をガチガチに固定します
BASE_DIR = '/home/pokazii/mysite/Comp_wagra_iga_project'
DATA_DIR = os.path.join(BASE_DIR, 'data')
STATUS_FILE = os.path.join(DATA_DIR, 'group_status.json')

# ★グループ構成：1〜3 = 実験群（継承あり）、4〜6 = コントロール群（継承なし）。各10人
NUM_GROUPS = 6
CONTROL_GROUPS = {4, 5, 6}

def get_relay(group_id):
    """グループに応じて、継承あり／なしのリレーモジュールを返す"""
    return relay_manager_control if group_id in CONTROL_GROUPS else relay_manager

def init_group_status():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    if not os.path.exists(STATUS_FILE):
        # 全グループ（実験群＋コントロール群）の状態を作成
        status = {f"group_{i}": {"completed": 0, "active_since": None} for i in range(1, NUM_GROUPS + 1)}
        with open(STATUS_FILE, 'w') as f:
            json.dump(status, f)

def assign_control_slot(g, now):
    """コントロール群用：同時に複数人を受け入れ、空いている一番小さい番号（1〜10）を返す"""
    done = g.setdefault("done", list(range(1, g["completed"] + 1)))  # 完了した番号
    active = g.setdefault("active", {})                                # 実験中の番号 → 開始時刻
    # 15分以上経った人は離脱とみなして番号を空ける
    for k, t in list(active.items()):
        if now - t > TIMEOUT_SEC:
            del active[k]
    for n in range(1, 11):
        if n not in done and str(n) not in active:
            active[str(n)] = now
            return n
    return None

def assign_user_to_group():
    """最大10人まで同時に割り当て、空いているグループをロックする"""
    init_group_status()
    with assignment_lock: # ここで同時アクセスを1人ずつ順番に処理する
        with open(STATUS_FILE, 'r') as f:
            status = json.load(f)

        now = time.time()
        # 既存のgroup_status.jsonに無いグループ（4〜6など）を自動で追加
        for gid in range(1, NUM_GROUPS + 1):
            status.setdefault(f"group_{gid}", {"completed": 0, "active_since": None})

        # グループ番号の小さい順に割り当てる（1つのグループを優先して埋める）
        for group_id in range(1, NUM_GROUPS + 1):
            g = status[f"group_{group_id}"]

            # コントロール群：継承が無いので同時に何人でも入れる（31→32→33…の順に埋まる）
            if group_id in CONTROL_GROUPS:
                n = assign_control_slot(g, now)
                if n is not None:
                    with open(STATUS_FILE, 'w') as f:
                        json.dump(status, f)
                    return group_id, n
                continue

            # 実験群：継承の順番を守るため、1グループにつき同時に1人だけ
            if g["completed"] < 10:
                # 誰も実験していない、または前回のアクセスから15分以上経過（離脱）している場合
                if g["active_since"] is None or (now - g["active_since"] > TIMEOUT_SEC):
                    # ロックをかける（実験開始時間を記録）
                    g["active_since"] = now
                    with open(STATUS_FILE, 'w') as f:
                        json.dump(status, f)

                    # グループIDと、そのグループの何人目かを返す
                    return group_id, g["completed"] + 1

        return None, None # 全グループが現在「実験中」または「10人完了済み」の場合

def complete_user_group(group_id, group_user_id):
    """実験が完了したらロックを解除し、完了人数を+1する"""
    with assignment_lock:
        with open(STATUS_FILE, 'r') as f:
            status = json.load(f)

        g = status[f"group_{group_id}"]
        if group_id in CONTROL_GROUPS:
            # コントロール群：その人の番号を「実験中」から「完了」に移す
            done = g.setdefault("done", list(range(1, g["completed"] + 1)))
            g.setdefault("active", {}).pop(str(group_user_id), None)
            if group_user_id not in done:
                done.append(group_user_id)
            g["completed"] = len(done)
        else:
            g["completed"] += 1
            g["active_since"] = None # ロック解除

        with open(STATUS_FILE, 'w') as f:
            json.dump(status, f)

app = Flask(__name__)
app.secret_key = 'iga_experiment_english'

# Initialize the data recorder
db = IGADatabase()

def get_visual_signature(gene):
    """Calculates the final visual output of a gene to prevent phenotype duplicates."""
    bg_idx = int(gene[0:5], 2)
    fg_idx = int(gene[5:10], 2)
    pt_idx = int(gene[10:15], 2) % len(wagara_decoder.PATTERNS)
    rt_idx = int(gene[15:17], 2) % len(wagara_decoder.ROTATIONS)
    sc_idx = int(gene[17:19], 2) % len(wagara_decoder.SCALES)

    bg_color = wagara_decoder.COLORS[bg_idx % len(wagara_decoder.COLORS)]
    temp_fg_idx = fg_idx
    fg_color = wagara_decoder.COLORS[temp_fg_idx % len(wagara_decoder.COLORS)]

    while bg_color == fg_color:
        temp_fg_idx += 1
        fg_color = wagara_decoder.COLORS[temp_fg_idx % len(wagara_decoder.COLORS)]

    return (pt_idx, bg_color, fg_color, rt_idx, sc_idx)



# --- 1. 使わないトップページ（検索避け） ---
@app.route('/')
def home():
    return '404 Not Found', 404

# --- 2. 隠し入り口（事前アンケート画面） ---
@app.route('/start_iga_experiment_2026_xyz')
def pre_survey():
    return render_template('pre_survey.html')

@app.route('/start', methods=['POST'])
def start_experiment():
    session['demo_age'] = request.form.get('age')
    session['demo_gender'] = request.form.get('gender')
    session['demo_is_japanese'] = request.form.get('is_japanese')
    session['demo_interest'] = request.form.get('interest')


    group_id, group_user_id = assign_user_to_group()

    if group_id is None:
        return "現在、全グループが実験中です。数分後に再度アクセスしてください。", 403

    global_user_id = (group_id - 1) * 10 + group_user_id

    session['group_id'] = group_id
    session['group_user_id'] = group_user_id
    session['user_id'] = global_user_id
    session['is_completed'] = False

    return redirect(url_for('start_user'))

# --- 4. ---
@app.route('/user_start')
def start_user():
    group_id = session.get('group_id')
    group_user_id = session.get('group_user_id')

    session['generation'] = 1
    session['population'] = get_relay(group_id).get_initial_population(group_id, group_user_id)
    session['start_time'] = time.time()
    session['history'] = []

    return redirect(url_for('experiment'))


# --- 5. メイン実験画面 ---
@app.route('/experiment', methods=['GET', 'POST'])
def experiment():
    if 'population' not in session:
        return redirect(url_for('pre_survey'))

    if request.method == 'POST':
        eval_time = time.time() - session['start_time']
        ratings = [int(request.form[f'rating_{i}']) for i in range(9)]

        for i in range(9):
            session['history'].append({
                'gene': session['population'][i],
                'score': ratings[i],
                'time': eval_time,
                'gen': session['generation']
            })

        # Determine inheritance flags
        inherited_flags = ["No"] * 9
        # コントロール群は継承しないので常に全て "No"
        if (session['generation'] == 1 and session['group_user_id'] > 1
                and session['group_id'] not in CONTROL_GROUPS):
            seeds = relay_manager.load_seeds(session['group_id'])
            seed_count = min(session['group_user_id'] - 1, len(seeds), 9)
            used_seeds = seeds[-seed_count:] if seed_count > 0 else []
            inherited_flags = ["Yes" if gene in used_seeds else "No" for gene in session['population']]

        # Record generation
        db.record_generation(
            user_id=session['user_id'],
            group_id=session['group_id'],
            gen_number=session['generation'],
            eval_time=eval_time,
            genes=session['population'],
            scores=ratings,
            inherited_flags=inherited_flags
        )

        # --- GA Logic (次世代の子供たちをあらかじめ作っておく) ---
        max_idx = ratings.index(max(ratings))
        best_gene = session['population'][max_idx]
        scaled_fitness = [(r - 1) ** 2 for r in ratings]

        unique_population = [best_gene]
        unique_signatures = [get_visual_signature(best_gene)]

        while len(unique_population) < 9:
            child = genetic_engine.create_one_child(session['population'], scaled_fitness)
            child_sig = get_visual_signature(child)

            attempts = 0
            while (child in unique_population or child_sig in unique_signatures) and attempts < 50:
                child = genetic_engine.mutate_gene(child)
                child_sig = get_visual_signature(child)
                attempts += 1

            attempts2 = 0
            while (child in unique_population or child_sig in unique_signatures) and attempts2 < 50:
                raw_child = "".join(random.choice(['0', '1']) for _ in range(19))
                child = genetic_engine.repair_gene(raw_child) # 修復を通す
                child_sig = get_visual_signature(child)
                attempts2 += 1

            unique_population.append(child)
            unique_signatures.append(child_sig)

        # 作成した次世代データをセッションに一時保存しておく
        session['next_population'] = unique_population

        # ★追加：第5世代 または 第10世代の分岐処理
        if session['generation'] == 5 or session['generation'] == 10:
            # -x['score'] でスコアが高い順、 -x['gen'] で世代が新しい順（後のジェネレーション優先）
            sorted_history = sorted(session['history'], key=lambda x: (-x['score'], -x['gen']))

            top_items = []
            seen = set()
            limit = 3 if session['generation'] == 5 else 5 # 5世代目は上位3つ、10世代目は上位5つ

            for item in sorted_history:
                if item['gene'] not in seen:
                    seen.add(item['gene'])
                    top_items.append(item['gene'])
                if len(top_items) == limit:
                    break

            session['top_items'] = top_items
            return redirect(url_for('selection_stage'))

        # 分岐しない（1〜4, 6〜9世代目）場合は、そのまま次の世代へ進む
        session['population'] = session['next_population']
        session['generation'] += 1
        session['start_time'] = time.time()
        # GETリクエストと同じように画面を描画するためリダイレクト
        return redirect(url_for('experiment'))

    # GETリクエスト時（画面表示）
    svgs = [wagara_decoder.decode_and_generate_svg(g) for g in session['population']]
    return render_template('index.html', svgs=svgs, gen=session['generation'], user_id=session['user_id'])


# --- 6. 選択画面（第5世代 / 第10世代） ---
@app.route('/selection', methods=['GET', 'POST'])
def selection_stage():
    if 'top_items' not in session:
        return redirect(url_for('pre_survey'))

    stage = session['generation'] # 5 または 10

    if request.method == 'POST':
        selected_gene = request.form['selected_gene']
        rating_10 = int(request.form['rating_10'])

        # 最終アンケート用のデータを保存（今回は1つだけ選ぶので、t2,t3はダミーを入れる）
        session['final_selections'] = {
            't1_gene': selected_gene, 't1_score': rating_10,
            't2_gene': 'N/A', 't2_score': 0,
            't3_gene': 'N/A', 't3_score': 0
        }

        # 第5世代でスコアが8未満の場合は、次世代（第6世代）へ進む
        if stage == 5 and rating_10 < 8:
            session['population'] = session['next_population']
            session['generation'] = 6
            session['start_time'] = time.time()
            return redirect(url_for('experiment'))

        # スコア7以上（第5世代） または 第10世代の場合は、実験完了！
        get_relay(session['group_id']).save_best_genes(session['group_id'], [selected_gene])
        if not session.get('is_completed'):
            complete_user_group(session['group_id'], session['group_user_id'])
            session['is_completed'] = True

        return redirect(url_for('survey'))

    # GETリクエスト時（画面表示）
    # SVGタグとGeneの情報をセットにしてテンプレートへ渡す
    display_items = []
    for gene in session['top_items']:
        display_items.append({
            'gene': gene,
            'svg': wagara_decoder.decode_and_generate_svg(gene)
        })

    return render_template('selection.html', top_items=display_items, stage=stage)


# --- 7. 事後アンケート（NASA-TLX版） ---
@app.route('/survey', methods=['GET', 'POST'])
def survey():
    if request.method == 'GET':
        final_selections = session.get('final_selections', {})
        selected_gene = final_selections.get('t1_gene', '')

        selected_svg = ""
        if selected_gene and selected_gene != 'N/A':
            selected_svg = wagara_decoder.decode_and_generate_svg(selected_gene)

        return render_template('post_survey.html', selected_svg=selected_svg)

    if request.method == 'POST':
        mental_demand = int(request.form.get('mental_demand', 3))
        frustration = int(request.form.get('frustration', 3))
        system_control = int(request.form.get('system_control', 3))

        ownership_1 = int(request.form.get('ownership_1', 0))
        ownership_2 = int(request.form.get('ownership_2', 0))
        ownership_3 = int(request.form.get('ownership_3', 0))
        purchase_intention = int(request.form.get('purchase_intention', 0))

        feedback = request.form.get('feedback', 'N/A')

        demographics = {
            'demo_age': session.get('demo_age', 'N/A'),
            'demo_gender': session.get('demo_gender', 'N/A'),
            'demo_is_japanese': session.get('demo_is_japanese', 'N/A'),
            'demo_interest': session.get('demo_interest', 'N/A')
        }

        final_selections = session.get('final_selections', {
            't1_gene': 'N/A', 't1_score': 0,
            't2_gene': 'N/A', 't2_score': 0,
            't3_gene': 'N/A', 't3_score': 0
        })

        db.record_survey_and_export(
            user_id=session['user_id'],
            group_id=session['group_id'],
            demographics=demographics,
            mental_demand=mental_demand,
            frustration=frustration,
            system_control=system_control,
            ownership_1=ownership_1,
            ownership_2=ownership_2,
            ownership_3=ownership_3,
            purchase_intention=purchase_intention,
            feedback=feedback,
            final_selections=final_selections
        )

        session.clear()
        return render_template('finish.html')