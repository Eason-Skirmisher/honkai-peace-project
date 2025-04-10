import json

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
        with open("ressources\students.json") as f:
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
network = SocialNetwork()
network.load_data(r"C:\Users\hiber\Desktop\honkai-peace---project\Social Life\students.json")
print("Thomas's friends:", network._get_student("thomas_dubois").relations.to_list())
common = network.find_shared_interests("emma_martin", "sophie_lambert")
print("emma_martin和sophie_lambert的共同兴趣:", common)
recs = network.recommend_friends("sophie_lambert")
print("给sophie_lambert的推荐好友（按共同兴趣数排序）：")
for username, interests in recs:
    print(f"- {username}: 共同兴趣 {len(interests)}个 ({', '.join(interests)})")