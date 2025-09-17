import time

users = {}
posts = []

def current_time():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())

class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.following = set()

    def follow(self, other_user):
        if other_user.username == self.username:
            print("❌ You can't follow yourself.")
        else:
            self.following.add(other_user.username)
            print(f"✅ You are now following {other_user.username}.")

    def post_message(self, content):
        post = {
            "author": self.username,
            "content": content,
            "timestamp": current_time()
        }
        posts.append(post)
        print("✅ Post created.")

    def view_feed(self):
        print("\n📰 Your Feed:")
        feed = [p for p in posts if p["author"] in self.following or p["author"] == self.username]
        for post in reversed(feed):
            print(f"[{post['timestamp']}] @{post['author']}: {post['content']}")
        if not feed:
            print("No posts to show.")
        print()


def register():
    username = input("Enter a username: ")
    if username in users:
        print("❌ Username already exists.")
        return None
    password = input("Enter a password: ")
    users[username] = User(username, password)
    print("✅ Registration successful.")
    return users[username]

def login():
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    user = users.get(username)
    if user and user.password == password:
        print(f"✅ Welcome back, {username}!")
        return user
    else:
        print("❌ Invalid credentials.")
        return None

def user_menu(user):
    while True:
        print("\n📋 Choose an option:")
        print("1. Post a message")
        print("2. View your feed")
        print("3. Follow a user")
        print("4. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            content = input("Enter your post: ")
            user.post_message(content)

        elif choice == "2":
            user.view_feed()

        elif choice == "3":
            to_follow = input("Enter the username to follow: ")
            if to_follow in users:
                user.follow(users[to_follow])
            else:
                print("❌ User not found.")

        elif choice == "4":
            print("👋 Logged out.")
            break

        else:
            print("❌ Invalid choice.")

def main():
    print("🎉 Welcome to SimpleSocial!")
    while True:
        print("\n🏠 Main Menu:")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register()

        elif choice == "2":
            user = login()
            if user:
                user_menu(user)

        elif choice == "3":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice.")

if __name__ == "__main__":
    main()
