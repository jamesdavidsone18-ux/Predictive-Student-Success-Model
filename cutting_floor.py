#student_data.to_csv('mapped_student_data.csv', index=False)
#print(student_data.head())
#print(student_data.info())
#print(student_data.columns)
#print(student_data['Target'].value_counts())
#print(student_data['Tuition fees up to date'].value_counts())

"""Creates Description CSV"""
#df_description = student_data.describe(include='object')
#df_description.to_csv('student_description.csv', index=False)
"""distribution = []
for col in student_data.columns:
    if pd.api.types.is_numeric_dtype(student_data[col]):
        data = (
            student_data[col]
            .value_counts(bins=5, normalize=True, sort=False)
        ).reset_index()
    else:
        data = (
            student_data[col]
            .value_counts(normalize=True)
        ).reset_index()
    data.columns = ["Category", "Percentage"]
    data["Variable"] = col
    distribution.append(data)
final_distribution = pd.concat(distribution, ignore_index=True)
final_distribution = final_distribution[["Variable", "Category", "Percentage"]]
final_distribution.to_csv("distribution.csv", index=False)"""

"""cross_tab = pd.crosstab(df[col], df[target_col])
            exportable_cross_tab = cross_tab.reset_index()
            exportable_cross_tab.to_csv('course_cross_tab.csv', index=False)
            sorted_cross_tab = cross_tab.sort_values(by=['Dropout'], ascending=False)
            sorted_cross_tab.plot(kind='bar', stacked=True, figsize=(10, 6), colormap='viridis')
            plt.title(f'Student Success Breakdown by {tab_name}')
            plt.ylabel('percent distribution')
            plt.xlabel(f'{tab_name}')
            plt.tight_layout()
            plt.savefig("Course_vs_success_Raw.png")
            print("Visualization saved!")"""

"""df['Prev Qual Grade Bins'] = pd.cut(df["Previous qualification (grade)"], bins=5)
            cross_tab = pd.crosstab(
                df["Prev Qual Grade Bins"],
                df['Target'],
                normalize='index')
            exportable_cross_tab = cross_tab.reset_index()
            exportable_cross_tab.to_csv('prev_qual_grade_cross_tab.csv', index=False)
            sorted_crosstab = cross_tab.sort_values(by=['Dropout'], ascending=False)
            cross_tab.plot(kind='bar', stacked=True, figsize=(10, 6), colormap='viridis')
            plt.title('Student Success Breakdown by prev Qual')
            plt.ylabel('percent distribution')
            plt.xlabel('Grade')
            plt.tight_layout()
            plt.savefig("prev_grade_vs_success.png")
            plt.show()"""