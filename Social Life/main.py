import json
import tkinter as tk
from tkinter import messagebox

class StudentNode:
    """Simplified student node (only contains username/interests/relations)"""
    def __init__(self, username, interests, relations):
        self.username = username      # Unique username
        self.interests = interests    # List of interests
        self.relations = LinkedList() # Use a custom linked list to store friends
        for friend in relations:
            self.relations.append(friend)

class LinkedListNode:
    """Linked list node class"""
    def __init__(self, data):
        self.data = data  # Data stored in the node
        self.next = None  # Pointer to the next node


class LinkedList:
    """Completely custom linked list implementation"""
    def __init__(self):
        self.head = None
    
    def append(self, data):
        """Append an element to the linked list"""
        new_node = LinkedListNode(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
    
    def contains(self, data):
        """Check if an element exists"""
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False
    
    def to_list(self):
        """Convert to a Python list (only for output)"""
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

class SocialNetwork:
    """Simplified social network system"""
    def __init__(self):
        self.students = LinkedList()  # Store all students
    
    def load_data(self, filename):
        """Load data from JSON (only extract required fields)"""
        try:
            with open(filename) as f:
                data = json.load(f)
                for s in data['students']:
                    student = StudentNode(
                        username=s['username'],
                        interests=s['interests'],
                        relations=s['relations']
                    )
                    self.students.append(student)
        except FileNotFoundError:
            print(f"Error: File {filename} not found.")
        except Exception as e:
            print(f"Error: An unknown error occurred: {e}")
    
    def _get_student(self, username):
        """Find a student by username"""
        current = self.students.head
        while current:
            if current.data.username == username:
                return current.data
            current = current.next
        return None
    
    def get_friends(self, username):
        """Get all friends of a specified user"""
        student = self._get_student(username)
        return student.relations.to_list() if student else []
    
    def find_shared_interests(self, username1, username2):
        """Find the shared interests of two users"""
        s1 = self._get_student(username1)
        s2 = self._get_student(username2)
        if not s1 or not s2:
            return []
        
        common = []
        # Manually implement list intersection (without using set)
        for interest in s1.interests:
            if interest in s2.interests and interest not in common:
                common.append(interest)
        return common
    
    def recommend_friends(self, username):
        """Friend recommendation based on shared interests"""
        recommendations = {}
        target = self._get_student(username)
        if not target:
            return []
        
        # Traverse all possible friends
        current = self.students.head
        while current:
            candidate = current.data
            # Exclude oneself and existing friends
            if candidate.username != username and not target.relations.contains(candidate.username):
                common = self.find_shared_interests(username, candidate.username)
                if common:
                    recommendations[candidate.username] = common
            current = current.next
        
        # Sort by the number of shared interests (manually implemented)
        sorted_rec = []
        while recommendations:
            max_user = max(recommendations, key=lambda k: len(recommendations[k]))
            sorted_rec.append((max_user, recommendations.pop(max_user)))
        return sorted_rec

class SocialNetworkGUI:
    def __init__(self, root, social_network):
        self.root = root
        self.root.title("Social Networking System")
        self.social_network = social_network

        # Load data button
        self.load_button = tk.Button(root, text="Load Data", command=self.load_data)
        self.load_button.pack(pady=10)

        # Username input box
        self.username_label = tk.Label(root, text="Enter Username:")
        self.username_label.pack()
        self.username_entry = tk.Entry(root)
        self.username_entry.pack()

        # Get friends button
        self.get_friends_button = tk.Button(root, text="Get Friends", command=self.get_friends)
        self.get_friends_button.pack(pady=10)

        # Find shared interests input boxes
        self.username1_label = tk.Label(root, text="Enter the first username:")
        self.username1_label.pack()
        self.username1_entry = tk.Entry(root)
        self.username1_entry.pack()

        self.username2_label = tk.Label(root, text="Enter the second username:")
        self.username2_label.pack()
        self.username2_entry = tk.Entry(root)
        self.username2_entry.pack()

        # Find shared interests button
        self.find_shared_interests_button = tk.Button(root, text="Find Shared Interests", command=self.find_shared_interests)
        self.find_shared_interests_button.pack(pady=10)

        # Recommend friends button
        self.recommend_friends_button = tk.Button(root, text="Recommend Friends", command=self.recommend_friends)
        self.recommend_friends_button.pack(pady=10)

        # Result display box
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
            self.result_text.insert(tk.END, f"Friends of {username}: {', '.join(friends)}")
        else:
            self.result_text.insert(tk.END, f"{username} not found or this user has no friends.")

    def find_shared_interests(self):
        username1 = self.username1_entry.get()
        username2 = self.username2_entry.get()
        common_interests = self.social_network.find_shared_interests(username1, username2)
        self.result_text.delete(1.0, tk.END)
        if common_interests:
            self.result_text.insert(tk.END, f"Shared interests of {username1} and {username2}: {', '.join(common_interests)}")
        else:
            self.result_text.insert(tk.END, f"{username1} and {username2} have no shared interests or the users do not exist.")

    def recommend_friends(self):
        username = self.username_entry.get()
        recommendations = self.social_network.recommend_friends(username)
        self.result_text.delete(1.0, tk.END)
        if recommendations:
            self.result_text.insert(tk.END, f"Recommended friends for {username}:\n")
            for friend, interests in recommendations:
                self.result_text.insert(tk.END, f"{friend}: {', '.join(interests)}\n")
        else:
            self.result_text.insert(tk.END, f"{username} not found or there are no recommended friends.")

if __name__ == "__main__":
    root = tk.Tk()
    social_network = SocialNetwork()
    app = SocialNetworkGUI(root, social_network)
    root.mainloop()    