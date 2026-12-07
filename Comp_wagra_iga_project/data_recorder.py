import csv
import os

# 絶対パスの設定
BASE_DIR = '/home/pokazii/mysite/Comp_wagra_iga_project'
DATA_DIR = os.path.join(BASE_DIR, 'data')

class IGADatabase:
    def __init__(self, filename="iga_experiment_data.csv"):
        self.filename = os.path.join(DATA_DIR, filename)
        os.makedirs(os.path.dirname(self.filename), exist_ok=True)

        # ▼ ここに Ownership_1, Ownership_2, Ownership_3 を追加 ▼
        self.headers = [
            "User_ID", "Group_ID",
            "Age", "Gender", "Is_Japanese", "Culture_Interest",
            "Generation_Number", "Eval_Time_sec",
            "Gene_1", "Score_1",
            "Gene_2", "Score_2",
            "Gene_3", "Score_3",
            "Gene_4", "Score_4",
            "Gene_5", "Score_5",
            "Gene_6", "Score_6",
            "Gene_7", "Score_7",
            "Gene_8", "Score_8",
            "Gene_9", "Score_9",
            "Inherited_Flags",
            "Top1_Gene", "Top1_Score10",
            "Mental_Demand", "Frustration", "System_Control",
            "Ownership_1", "Ownership_2", "Ownership_3","Purchase_Intention", "Feedback"  # ★追加
        ]

    def record_generation(self, user_id, group_id, gen_number, eval_time, genes, scores, inherited_flags):
        row_data = {
            "User_ID": user_id,
            "Group_ID": group_id,
            "Generation_Number": gen_number,
            "Eval_Time_sec": round(eval_time, 2),
            "Inherited_Flags": "|".join(inherited_flags)
        }

        for i in range(9):
            if inherited_flags[i] == "Yes":
                row_data[f"Gene_{i+1}"] = f"@{genes[i]}"
            else:
                row_data[f"Gene_{i+1}"] = genes[i]
            row_data[f"Score_{i+1}"] = scores[i]

        file_exists = os.path.isfile(self.filename)
        with open(self.filename, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=self.headers)
            if not file_exists:
                writer.writeheader()
            writer.writerow(row_data)

    # ★引数に ownership_1, ownership_2, ownership_3 を追加
    def record_survey_and_export(self, user_id, group_id, demographics, mental_demand, frustration, system_control, ownership_1, ownership_2, ownership_3,purchase_intention, feedback, final_selections):
        row_data = {
            "User_ID": user_id,
            "Group_ID": group_id,
            "Generation_Number": "Final_Survey",

            "Age": demographics.get('demo_age', 'N/A'),
            "Gender": demographics.get('demo_gender', 'N/A'),
            "Is_Japanese": demographics.get('demo_is_japanese', 'N/A'),
            "Culture_Interest": demographics.get('demo_interest', 'N/A'),

            "Top1_Gene": final_selections.get('t1_gene', 'N/A'),
            "Top1_Score10": final_selections.get('t1_score', 0),
            "Mental_Demand": mental_demand,
            "Frustration": frustration,
            "System_Control": system_control,
            "Ownership_1": ownership_1,  # ★追加
            "Ownership_2": ownership_2,  # ★追加
            "Ownership_3": ownership_3,  # ★追加
            "Purchase_Intention": purchase_intention,
            "Feedback": feedback
        }

        file_exists = os.path.isfile(self.filename)
        with open(self.filename, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=self.headers)
            if not file_exists:
                writer.writeheader()
            writer.writerow(row_data)

        # 自動で並び替える処理
        try:
            with open(self.filename, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                all_rows = list(reader)

            def get_id_for_sort(row):
                try:
                    return int(str(row.get('User_ID', '0')).replace('User_', ''))
                except ValueError:
                    return 999999

            all_rows.sort(key=get_id_for_sort)

            with open(self.filename, mode='w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=self.headers)
                writer.writeheader()
                writer.writerows(all_rows)
        except Exception as e:
            print(f"ソート中にエラーが発生しました: {e}")