# Student Performance Analyzer using NumPy

import numpy as np

# Generate Dataset
def generate_data(num_students=10, num_subjects=3):
    data = np.random.randint(40, 100, size=(num_students, num_subjects))
    return data


# Calculate Metrics
def calculate_metrics(data):
    total = np.sum(data, axis=1)
    average = np.mean(data, axis=1)
    std_dev = np.std(data, axis=1)
    return total, average, std_dev


# Assign Grades
def assign_grades(average):
    grades = np.where(average >= 90, 'A',
             np.where(average >= 75, 'B',
             np.where(average >= 60, 'C', 'Fail')))
    return grades


# Ranking System
def rank_students(total):
    return np.argsort(-total)


# Additional Analysis
def additional_analysis(data, average):
    subject_avg = np.mean(data, axis=0)
    subject_toppers = np.argmax(data, axis=0)

    class_avg = np.mean(average)
    above_avg_students = np.where(average > class_avg)[0]

    return subject_avg, subject_toppers, class_avg, above_avg_students


# Normalize Data
def normalize_data(data):
    return (data - np.min(data)) / (np.max(data) - np.min(data))


# Add Bonus Marks
def add_bonus(data, bonus=5):
    return data + bonus


# Display Results
def display_results(data, total, average, std_dev, grades, ranks):
    print("\nSTUDENT PERFORMANCE REPORT\n")

    for i in range(len(data)):
        print(f"Student {i+1}: Marks={data[i]}, Total={total[i]}, "
              f"Avg={average[i]:.2f}, Std={std_dev[i]:.2f}, Grade={grades[i]}")

    print("\n Ranking (Top to Bottom):", ranks + 1)


# Main Function
def main():
    data = generate_data()

    print("Raw Dataset:\n", data)

    total, average, std_dev = calculate_metrics(data)
    grades = assign_grades(average)
    ranks = rank_students(total)

    subject_avg, subject_toppers, class_avg, above_avg_students = additional_analysis(data, average)

    normalized_data = normalize_data(data)
    updated_data = add_bonus(data)

    display_results(data, total, average, std_dev, grades, ranks)

    print("\n Subject-wise Average:", subject_avg)
    print(" Subject Toppers:", subject_toppers + 1)
    print(" Class Average:", round(class_avg, 2))
    print(" Above Average Students:", above_avg_students + 1)

    print("\n Normalized Data:\n", normalized_data)
    print("\n Data after Bonus Marks:\n", updated_data)

if __name__ == "__main__":
    main()
