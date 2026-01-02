import collections

# import module to enable the high performance for queue and BFS / Shortest path algorithms

# I created a linked list here for neighborhood relationships
class ConnectionNode:
    def __init__(self, user_id):
        self.user_id = user_id
        self.next = None


# we create a node for each user
class UserNode:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        # Adjencency List
        self.following_head = None #this variable holds the top circle in the list of people the user follows
        # for influencer analysis
        self.follower_count = 0

#social media is represented here
class SocialMediaGraph:
    def __init__(self):
        # hash table when we give a user_id we can find it among a lot of users at O(1) time
        self.users = {}

    def add_user(self, user_id, name):
        new_user = UserNode(user_id, name)
        self.users[user_id] = new_user # add to hash table

    def add_interaction(self, follower_id, followed_id):
        """ follower_id, followed_id yi takip ediyor. """
        if follower_id in self.users and followed_id in self.users:

            new_conn = ConnectionNode(followed_id) #a new chain representing the person being followed
            new_conn.next = self.users[follower_id].following_head #linked list logic
            self.users[follower_id].following_head = new_conn

            # increase the follower count of the person being followed
            self.users[followed_id].follower_count += 1

    # INFLUENCER ANALYSIS
    def get_top_5_influencers(self):
        scores = []
        for uid in self.users: #uid = user_id
            scores.append((self.users[uid].name, self.users[uid].follower_count))

        # Sorting from highest to lowest follower count
        scores.sort(key=lambda x: x[1], reverse=True)
        return scores[:5]

    #BFS Function
    def count_reachable(self, start_id):
        if start_id not in self.users: return 0
        visited = {start_id}
        queue = collections.deque([start_id]) #QUEUE we put the person who call first in the queue

        while queue:
            curr_id = queue.popleft() #take the user at the front of the queue outside to process their transaction
            curr_conn = self.users[curr_id].following_head #LINKEDLIST it goes to the top of the ll of user that user follows
            while curr_conn:
                if curr_conn.user_id not in visited:
                    visited.add(curr_conn.user_id)
                    queue.append(curr_conn.user_id)
                curr_conn = curr_conn.next
        return len(visited) - 1

    #DFS Funciton
    def find_communities(self):
        visited = set() #adding the previously listed users here prevents listing the same users again
        communities = []
        for user_id in self.users: # control all users.
            if user_id not in visited:
                community = []
                self._dfs_helper(user_id, visited, community)
                communities.append(community)
        return communities

    def _dfs_helper(self, curr_id, visited, community): #recursive structure
        visited.add(curr_id)
        community.append(self.users[curr_id].name)
        curr_conn = self.users[curr_id].following_head
        while curr_conn:
            if curr_conn.user_id not in visited:
                self._dfs_helper(curr_conn.user_id, visited, community) #if the person hasn't seen before the function calls itself again
            curr_conn = curr_conn.next

    # Shortest Path with BFS
    def find_shortest_path(self, start_id, target_id):
        if start_id not in self.users or target_id not in self.users:
            return None
        queue = collections.deque([[start_id]])
        visited = {start_id}

        while queue:
            path = queue.popleft()
            node_id = path[-1]

            if node_id == target_id:
                return [self.users[uid].name for uid in path]

            curr = self.users[node_id].following_head
            while curr:
                if curr.user_id not in visited:
                    visited.add(curr.user_id)
                    new_path = list(path)
                    new_path.append(curr.user_id)
                    queue.append(new_path)
                curr = curr.next
        return None


sg = SocialMediaGraph()
names = {1: "Merve", 2: "Emre", 3: "Yağmur", 4: "Naz", 5: "Ozan", 6: "Buğra", 7: "Can", 8: "Selin", 9: "Elif",
         10: "Deniz"}
for uid, name in names.items():
    sg.add_user(uid, name)

# follower -> followed
sg.add_interaction(2, 1)  # Emre -> Merve
sg.add_interaction(3, 2)  # Yağmur -> Emre
sg.add_interaction(4, 3)  # Naz -> Yağmur
sg.add_interaction(7, 3)  # Can -> Yağmur
sg.add_interaction(8, 3)  # Selin -> Yağmur
sg.add_interaction(1, 5)  # Merve -> Ozan
sg.add_interaction(9, 5)  # Elif -> Ozan
sg.add_interaction(10, 5)  # Deniz -> Ozan
sg.add_interaction(6, 5)  # Buğra -> Ozan
sg.add_interaction(9, 10)  # Elif -> Deniz
sg.add_interaction(6, 9)  # Buğra -> Elif


print("INFLUENCER TOP 5")
for i, (name, count) in enumerate(sg.get_top_5_influencers(), 1):
    print(f"{i}. {name}: {count} Follower.")

print("\n 2. BFS ANALYSIS")
for uid, u in sg.users.items():
    print(f"Through {u.name} {sg.count_reachable(uid)} people can be reached.")

print("\n3.DFS ANALYSIS")
for i, comm in enumerate(sg.find_communities(), 1):
    print(f"Community {i}: {', '.join(comm)}")

print("\n5. SHORTEST PATH ")
path = sg.find_shortest_path(6, 10)
print(f"Shortest path Buğra -> Deniz: {' -> '.join(path) if path else 'No Path'}")