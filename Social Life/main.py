import json
import tkinter as tk
from tkinter import messagebox

class StudentNode:
    """简化版学生节点（仅含username/interests/relations）"""
    def __init__(self, username, interests, relations):
        self.username = username      # 唯一用户名
        self.interests = interests    # 兴趣列表
        self.relations = LinkedList() # 使用自定义链表存储好友
        for friend in relations:
            self.relations.append(friend)

class LinkedListNode:
    """链表节点类"""
    def __init__(self, data):
        self.data = data  # 节点存储的数据
        self.next = None  # 指向下一个节点的指针


class LinkedList:
    """完全自定义链表实现"""
    def __init__(self):
        self.head = None
    
    def append(self, data):
        """链表追加元素"""
        new_node = LinkedListNode(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
    
    def contains(self, data):
        """检查元素是否存在"""
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False
    
    def to_list(self):
        """转换为Python列表（仅用于输出）"""
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

class SocialNetwork:
    """精简版社交网络系统"""
    def __init__(self):
        self.students = LinkedList()  # 存储所有学生
    
    def load_data(self, filename):
        """从JSON加载数据（仅提取所需字段）"""
        with open(filename) as f:
            data = json.load(f)
            for s in data['students']:
                student = StudentNode(
                    username=s['username'],
                    interests=s['interests'],
                    relations=s['relations']
                )
                self.students.append(student)
    
    def _get_student(self, username):
        """根据用户名查找学生"""
        current = self.students.head
        while current:
            if current.data.username == username:
                return current.data
            current = current.next
        return None
    
    def get_friends(self, username):
        """获取指定用户的所有好友"""
        student = self._get_student(username)
        return student.relations.to_list() if student else []
    
    def find_shared_interests(self, username1, username2):
        """找出两个用户的共同兴趣"""
        s1 = self._get_student(username1)
        s2 = self._get_student(username2)
        if not s1 or not s2:
            return []
        
        common = []
        # 手动实现列表交集（不使用set）
        for interest in s1.interests:
            if interest in s2.interests and interest not in common:
                common.append(interest)
        return common
    
    def recommend_friends(self, username):
        """基于共同兴趣的好友推荐"""
        recommendations = {}
        target = self._get_student(username)
        if not target:
            return []
        
        # 遍历所有可能的好友
        current = self.students.head
        while current:
            candidate = current.data
            # 排除自己和已有好友
            if candidate.username != username and not target.relations.contains(candidate.username):
                common = self.find_shared_interests(username, candidate.username)
                if common:
                    recommendations[candidate.username] = common
            current = current.next
        
        # 按共同兴趣数量排序（手动实现）
        sorted_rec = []
        while recommendations:
            max_user = max(recommendations, key=lambda k: len(recommendations[k]))
            sorted_rec.append((max_user, recommendations.pop(max_user)))
        return sorted_rec
class SocialNetworkGUI:
    def __init__(self, root, social_network):
        self.root = root
        self.root.title("social networking system")
        self.social_network = social_network

        # 加载数据按钮
        self.load_button = tk.Button(root, text="load data", command=self.load_data)
        self.load_button.pack(pady=10)

        # 用户名输入框
        self.username_label = tk.Label(root, text="Enter user name:")
        self.username_label.pack()
        self.username_entry = tk.Entry(root)
        self.username_entry.pack()

        # 获取好友按钮
        self.get_friends_button = tk.Button(root, text="Get friends", command=self.get_friends)
        self.get_friends_button.pack(pady=10)

        # 查找共同兴趣输入框
        self.username1_label = tk.Label(root, text="Input the first user name:")
        self.username1_label.pack()
        self.username1_entry = tk.Entry(root)
        self.username1_entry.pack()

        self.username2_label = tk.Label(root, text="Enter the second user name:")
        self.username2_label.pack()
        self.username2_entry = tk.Entry(root)
        self.username2_entry.pack()

        # 查找共同兴趣按钮
        self.find_shared_interests_button = tk.Button(root, text="Find common interests", command=self.find_shared_interests)
        self.find_shared_interests_button.pack(pady=10)

        # 推荐好友按钮
        self.recommend_friends_button = tk.Button(root, text="Recommend friends", command=self.recommend_friends)
        self.recommend_friends_button.pack(pady=10)

        # 结果显示框
        self.result_text = tk.Text(root, height=10, width=50)
        self.result_text.pack(pady=10)

    def load_data(self):
        try:
            self.social_network.load_data("Social Life/students.json")
            messagebox.showinfo("Success", "Data loaded successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Data loading failed: {e}")

    def get_friends(self):
        username = self.username_entry.get()
        friends = self.social_network.get_friends(username)
        self.result_text.delete(1.0, tk.END)
        if friends:
            self.result_text.insert(tk.END, f"{username} Friends of: {', '.join(friends)}")
        else:
            self.result_text.insert(tk.END, f"Not found {username} Or this user has no friends.")

    def find_shared_interests(self):
        username1 = self.username1_entry.get()
        username2 = self.username2_entry.get()
        common_interests = self.social_network.find_shared_interests(username1, username2)
        self.result_text.delete(1.0, tk.END)
        if common_interests:
            self.result_text.insert(tk.END, f"{username1} and {username2} Common interests are.: {', '.join(common_interests)}")
        else:
            self.result_text.insert(tk.END, f"{username1} and {username2} There is no common interest or the user does not exist.")

    def recommend_friends(self):
        username = self.username_entry.get()
        recommendations = self.social_network.recommend_friends(username)
        self.result_text.delete(1.0, tk.END)
        if recommendations:
            self.result_text.insert(tk.END, f"{username} recommended friends have:\n")
            for friend, interests in recommendations:
                self.result_text.insert(tk.END, f"{friend}: {', '.join(interests)}\n")
        else:
            self.result_text.insert(tk.END, f"Not found {username} Or there is no recommended friend.")

if __name__ == "__main__":
    root = tk.Tk()
    social_network = SocialNetwork()
    app = SocialNetworkGUI(root, social_network)
    root.mainloop()