# James Davidson
# Predictive Student Success Module
# 09-02-2026


import numpy as np
import os
import re
import pandas as pd
import mappings as cfg
from scipy.stats import chi2_contingency
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report


# Force pandas to display every single column without truncation
pd.set_option('display.max_columns', None)
# Force pandas to print everything on a wide canvas without wrapping lines early
pd.set_option('display.width', 1000)


def map_and_export_data(csv_file):
    df = pd.read_csv(csv_file, delimiter=';', quoting=3)
    df.columns = df.columns.str.replace('"', '')
    df = df.rename(columns={'Daytime/evening attendance\t': 'Daytime/evening attendance'})
    df = df.replace(cfg.master_map)
    df.to_csv("mapped_student_data.csv", index=False)
    return df
#map_and_export_data("student_data.csv")

def sanitize_file(name):
    return re.sub(r'[^a-zA-Z0-9_-]', '_', name).strip('_')

def create_distribution(df_path):
    """Create Distribution CSV"""
    df = pd.read_csv(df_path)
    #initialize distribution list
    object_distribution = []
    #loop over each object in column
    for col in df.select_dtypes(include=['object', 'string']).columns:
        #gets percentage value count and resets index
        data = (df[col].value_counts(normalize=True) * 100).reset_index()
        #renames columns by position
        data.columns = ["Category", "Percentage"]
        #tracks what variable this row belongs to
        data["Variable"] = col
        object_distribution.append(data)
    #concats everything in distribution list together
    final_distribution = pd.concat(object_distribution, ignore_index=True)
    #organizes all columns nicely
    final_distribution = final_distribution[["Variable", "Category", "Percentage"]]
    final_distribution.to_csv("distribution.csv", index=False)
    return final_distribution

#create_distribution("mapped_student_data.csv")

"""Creates Cross Tab CSV"""


def create_cross_tab(df_path, target_col='Target', output_dir='output', normalize=True):
    df = pd.read_csv(df_path)
    os.makedirs(output_dir, exist_ok=True)
    norm_mode = 'index' if normalize else False
    for col in df.columns:
        if col == target_col:
            continue

        tab_name = sanitize_file(col)

        if pd.api.types.is_object_dtype(df[col]) or pd.api.types.is_string_dtype(df[col]):
            feature_series = df[col]

        elif pd.api.types.is_numeric_dtype(df[col]):
            if df[col].nunique() > 10:
                feature_series = pd.cut(df[col], bins=5)
            else:
                feature_series = df[col]
        else:
            continue

        cross_tab = pd.crosstab(feature_series, df[target_col], normalize=norm_mode)
        if normalize:
            cross_tab = cross_tab * 100

        csv_path = os.path.join(output_dir, f"{tab_name}_cross_tab.csv")
        cross_tab.reset_index().to_csv(csv_path, index=False)

        if 'Dropout' in cross_tab.columns:
            cross_tab = cross_tab.sort_values(by='Dropout', ascending = False)

        ax = cross_tab.plot(kind='bar', stacked=True,figsize=(10,6), colormap='viridis')
        ax.set_title(f"Student Success Breakdown by {col}")
        ax.set_ylabel('Percentage' if normalize else 'Student Count')
        ax.set_xlabel(col)
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()

        img_path = os.path.join(output_dir, f"{tab_name}_vs_success.png")
        plt.savefig(img_path)
        plt.close()
    print(f"All cross-tabs and charts saved to '{output_dir}/'.")

#create_cross_tab("mapped_student_data.csv",'Target','output2', False )


"""Calculate Pvalues for each Column"""
def calc_pvalues(df_path, target_col='Target', output_csv='significance.csv'):
    df = pd.read_csv(df_path)
    results = []

    for col in df.columns:
        if col == target_col:
            continue

        if pd.api.types.is_object_dtype(df[col]) or pd.api.types.is_string_dtype(df[col]):
            feature_series = df[col]

        elif pd.api.types.is_numeric_dtype(df[col]):
            if df[col].nunique() > 10:
                feature_series = pd.cut(df[col], bins=5)
            else:
                feature_series = df[col]
        else:
            continue

        table = pd.crosstab(feature_series, df[target_col])
        try:
            _, p_val, _, _ = chi2_contingency(table)
            results.append({"Column Name": col, "P-Value": p_val})
        except Exception as e:
            print(f"Skipping column {col} due to evaluation error: {e}")
    if not results:
        print('No valid columns found for chi-square evaluation.')
        return None
    significance_df = pd.DataFrame(results).sort_values(by=['P-Value'], ascending=False)
    significance_df.to_csv(output_csv, index=False)
    print(f"Saved significance results to '{output_csv}'.")
    return significance_df

#calc_pvalues('mapped_student_data.csv')


def add_dropout_risk(df_path, output_csv='dropout_risk.csv'):
    df = pd.read_csv(df_path)
    risk_tiers = {
        'Very Low Risk': (0.0, 0.2),
        'Low Risk': (0.2, 0.4),
        'Medium Risk': (0.4, 0.6),
        'High Risk': (0.6, 0.8),
        'Very High Risk': (0.8, 1.0)
    }

    known_mask = df['Target'].isin(['Dropout', 'Graduate'])
    known_df = df[known_mask]
    y = (known_df['Target'] == 'Dropout').astype(int)

    x_all = pd.get_dummies(df.drop(columns=['Target', 'Curricular units 2nd sem (credited)', 'Curricular units 2nd sem (enrolled)', 'Curricular units 2nd sem (evaluations)', 'Curricular units 2nd sem (approved)', 'Curricular units 2nd sem (grade)', 'Curricular units 2nd sem (without evaluations)']), drop_first=True)
    x_known = x_all[known_mask]

    x_train, x_test, y_train, y_test = train_test_split(x_known, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier( random_state=42)
    model.fit(x_train, y_train)
    #print(classification_report(y_test, model.predict(x_test)))
    df['Dropout Risk Score'] = model.predict_proba(x_all)[:, 1]
    df['Risk Tier'] = pd.cut(df['Dropout Risk Score'], bins=[0, 0.2, 0.4, 0.6, 0.8, 1], labels=list(risk_tiers.keys()), include_lowest=True)
    df.to_csv(output_csv, index=False)

add_dropout_risk('mapped_student_data.csv')

    
