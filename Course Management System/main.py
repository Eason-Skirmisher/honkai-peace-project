import json

# ------------------------------
# 1. Define core classes
# 1. 定义核心类
# ------------------------------
class Student:
    def __init__(self, username, fullName, age, school, interests, relations, followed_courses):
        # Student's username
        # 学生的用户名
        self.username = username
        # Student's full name
        # 学生的全名
        self.fullName = fullName
        # Student's age
        # 学生的年龄
        self.age = age
        # Student's school
        # 学生所在的学校
        self.school = school
        # Student's interests
        # 学生的兴趣爱好
        self.interests = interests
        # Student's relations
        # 学生的人际关系
        self.relations = relations
        # Courses the student is following
        # 学生正在学习的课程
        self.followed_courses = followed_courses
        # IDs of completed courses
        # 已完成课程的ID
        self.completed_course_ids = []
        # Grades for each course (course ID: grade)
        # 每门课程的成绩（课程ID: 成绩）
        self.course_grades = {}

class Course:
    def __init__(self, course_id, title, department, credits, professor, schedule, description, prerequisites):
        # Course ID
        # 课程ID
        self.course_id = course_id
        # Course title
        # 课程标题
        self.title = title
        # Course department
        # 课程所属部门
        self.department = department
        # Course credits
        # 课程学分
        self.credits = credits
        # Course professor
        # 授课教授
        self.professor = professor
        # Course schedule
        # 课程时间表
        self.schedule = schedule
        # Course description
        # 课程描述
        self.description = description
        # Prerequisite courses
        # 先修课程
        self.prerequisites = prerequisites

class SimpleQueue:
    def __init__(self):
        # List to store queue items
        # 用于存储队列元素的列表
        self.items = []

    def enqueue(self, item):
        # Add an item to the queue
        # 向队列中添加一个元素
        self.items.append(item)

    def dequeue(self):
        # Remove and return the first item from the queue if it exists
        # 如果队列不为空，移除并返回队列的第一个元素
        return self.items.pop(0) if self.items else None

    def is_empty(self):
        # Check if the queue is empty
        # 检查队列是否为空
        return len(self.items) == 0

# ------------------------------
# 2. Load JSON files
# 2. 加载JSON文件
# ------------------------------
def load_courses_from_file(file_path):
    try:
        # Open the JSON file and load the data
        # 打开JSON文件并加载数据
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        courses = []
        for course_data in data['courses']:
            # Extract course information from the JSON data
            # 从JSON数据中提取课程信息
            course_id = course_data['courseId']
            title = course_data['title']
            department = course_data.get('department', '')
            credits = course_data.get('credits', 0)
            professor = course_data.get('professor', '')
            schedule = course_data.get('schedule', {})
            description = course_data.get('description', '')
            prerequisites = course_data.get('prerequisites', [])

            # Create a Course object and add it to the list
            # 创建一个Course对象并添加到列表中
            courses.append(Course(course_id, title, department, credits, professor, schedule, description, prerequisites))
        return courses
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")
        return []
    except json.JSONDecodeError:
        print(f"Error: Failed to decode JSON from {file_path}.")
        return []

def load_students_from_file(file_path):
    try:
        # Open the JSON file and load the data
        # 打开JSON文件并加载数据
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        students = []
        for student_data in data['students']:
            # Extract student information from the JSON data
            # 从JSON数据中提取学生信息
            username = student_data['username']
            fullName = student_data['fullName']
            age = student_data['age']
            school = student_data['school']
            interests = student_data['interests']
            relations = student_data['relations']
            followed_courses = student_data['followed_courses']

            # Create a Student object and add it to the list
            # 创建一个Student对象并添加到列表中
            students.append(Student(username, fullName, age, school, interests, relations, followed_courses))
        return students
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")
        return []
    except json.JSONDecodeError:
        print(f"Error: Failed to decode JSON from {file_path}.")
        return []

def load_grades_from_file(file_path):
    try:
        # Open the JSON file and load the data
        # 打开JSON文件并加载数据
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data['grades_per_course']
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")
        return {}
    except json.JSONDecodeError:
        print(f"Error: Failed to decode JSON from {file_path}.")
        return {}

# ------------------------------
# 3. Implement core functions
# 3. 实现核心功能
# ------------------------------
def merge_sort(students, key=None):
    # Base case: if the list has 0 or 1 elements, it is already sorted
    # 基本情况：如果列表有0或1个元素，则已经排序
    if len(students) <= 1:
        return students
    # Divide the list into two halves
    # 将列表分成两半
    mid = len(students) // 2
    # Recursively sort the left half
    # 递归地对左半部分进行排序
    left = merge_sort(students[:mid], key)
    # Recursively sort the right half
    # 递归地对右半部分进行排序
    right = merge_sort(students[mid:], key)
    # Merge the two sorted halves
    # 合并两个已排序的半部分
    return merge(left, right, key)

def merge(left, right, key):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        # Get the key values for comparison
        # 获取用于比较的键值
        left_val = get_key_value(left[i], key)
        right_val = get_key_value(right[j], key)

        if left_val <= right_val:
            # If the left value is smaller, add it to the merged list
            # 如果左值较小，将其添加到合并后的列表中
            merged.append(left[i])
            i += 1
        else:
            # If the right value is smaller, add it to the merged list
            # 如果右值较小，将其添加到合并后的列表中
            merged.append(right[j])
            j += 1
    # Add the remaining elements from the left list
    # 添加左列表中剩余的元素
    merged.extend(left[i:])
    # Add the remaining elements from the right list
    # 添加右列表中剩余的元素
    merged.extend(right[j:])
    return merged

def get_key_value(student, key):
    if callable(key):
        # If the key is a function, call it with the student object
        # 如果键是一个函数，则使用学生对象调用它
        return key(student)
    elif key == 'fullName':
        # If the key is 'fullName', return the student's full name
        # 如果键是 'fullName'，返回学生的全名
        return student.fullName
    elif key == 'average_score':
        # If the key is 'average_score', calculate the average score
        # 如果键是 'average_score'，计算平均成绩
        scores = list(student.course_grades.values())
        return sum(scores) / len(scores) if scores else 0
    else:
        # If the key is invalid, raise an error
        # 如果键无效，抛出错误
        raise ValueError("Invalid key")

def can_enroll(student, course):
    # Check if the student has completed all prerequisite courses
    # 检查学生是否完成了所有先修课程
    return all(prereq in student.completed_course_ids for prereq in course.prerequisites)

# ------------------------------
# 4. Initialize data
# 4. 初始化数据
# ------------------------------
COURSE_JSON_PATH = r"C:\Users\Lenovo\Desktop\honkai-peace---project\ressources\courses.json"
STUDENT_JSON_PATH = r"C:\Users\Lenovo\Desktop\honkai-peace---project\ressources\students.json"
GRADES_JSON_PATH = r"C:\Users\Lenovo\Desktop\honkai-peace---project\ressources\grades.json"

# Load courses from the JSON file
# 从JSON文件中加载课程信息
courses = load_courses_from_file(COURSE_JSON_PATH)
# Load students from the JSON file
# 从JSON文件中加载学生信息
students = load_students_from_file(STUDENT_JSON_PATH)
# Load grades from the JSON file
# 从JSON文件中加载成绩信息
grades = load_grades_from_file(GRADES_JSON_PATH)

# Initialize student course data
# 初始化学生课程数据
for student in students:
    for course_id, grade_list in grades.items():
        if student.username in grade_list:
            # Add the course ID to the list of completed courses
            # 将课程ID添加到已完成课程列表中
            student.completed_course_ids.append(course_id)
            # Convert grade list elements to float and calculate the average grade
            # 将成绩列表元素转换为浮点数并计算平均成绩
            grade_list = [float(grade) for grade in grade_list[student.username]]
            student.course_grades[course_id] = sum(grade_list) / len(grade_list)

# Create a scheduling queue
# 创建一个调度队列
scheduling_queue = SimpleQueue()
# Add a scheduling request to the queue
# 向队列中添加一个调度请求
scheduling_queue.enqueue("Adjust the schedule of CS101")
# Add another scheduling request to the queue
# 向队列中添加另一个调度请求
scheduling_queue.enqueue("Add a laboratory for MATH101")

# ------------------------------
# 5. Command-line interactive interface
# 5. 命令行交互界面
# ------------------------------
def main_menu():
    while True:
        print("\n=== Course Management System ===")
        print("1. View all courses")
        print("2. Sort students by name")
        print("3. Sort students by average score")
        print("4. Check enrollment eligibility")
        print("5. Process scheduling requests")
        print("6. Sort students by course grade")
        print("7. Exit")
        choice = input("Please enter your choice: ")

        if choice == "1":
            print("\nCourse List:")
            for course in courses:
                # Format prerequisite courses as a string
                # 将先修课程格式化为字符串
                prereqs = ", ".join(course.prerequisites) if course.prerequisites else "None"
                print(f"- {course.course_id}: {course.title} (Prerequisites: {prereqs})")

        elif choice == "2":
            # Sort students by full name
            # 按全名对学生进行排序
            sorted_students = merge_sort(students.copy(), key='fullName')
            print("\nStudents sorted by name:")
            for s in sorted_students:
                print(f"- {s.fullName}")

        elif choice == "3":
            # Sort students by average score
            # 按平均成绩对学生进行排序
            sorted_students = merge_sort(students.copy(), key='average_score')
            print("\nStudents sorted by average score:")
            for s in sorted_students:
                print(f"- {s.fullName} (Average Score: {s.course_grades})")

        elif choice == "4":
            student_username = input("Student username: ")
            course_id = input("Course ID: ")
            # Find the student by username
            # 按用户名查找学生
            student = next((s for s in students if s.username == student_username), None)
            # Find the course by course ID
            # 按课程ID查找课程
            course = next((c for c in courses if c.course_id == course_id), None)
            if student and course:
                if can_enroll(student, course):
                    print(f"\n✅ {student.fullName} is eligible to enroll in {course_id}")
                else:
                    # Find missing prerequisite courses
                    # 查找缺失的先修课程
                    missing = [p for p in course.prerequisites if p not in student.completed_course_ids]
                    print(f"\n❌ Unable to enroll: Missing prerequisite courses {', '.join(missing)}")
            else:
                print("Error: Student or course does not exist")

        elif choice == "5":
            if scheduling_queue.is_empty():
                print("\nNo pending scheduling requests")
            else:
                req = scheduling_queue.dequeue()
                print(f"\nProcessing request: {req}")
                print(f"Remaining requests: {len(scheduling_queue.items)}")

        elif choice == "6":
            course_id = input("Course ID: ")
            # Collect students enrolled in the course
            # 收集选修该课程的学生
            enrolled_students = [s for s in students if course_id in s.course_grades]
            if not enrolled_students:
                print("Error: No students are enrolled in this course")
                continue
            # Sort students by course grade
            # 按课程成绩对学生进行排序
            sorted_students = merge_sort(enrolled_students.copy(), key=lambda s: s.course_grades[course_id])
            print(f"\nStudents sorted by {course_id} grade:")
            for s in sorted_students:
                print(f"- {s.fullName}: {s.course_grades[course_id]}")

        elif choice == "7":
            print("Exiting the system")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main_menu()