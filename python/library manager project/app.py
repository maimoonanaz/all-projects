import streamlit as st
import json

# Load books from file
def load_books():
    try:
        with open("library.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

# Save books to file
def save_books(books):
    with open("library.json", "w") as file:
        json.dump(books, file, indent=4)

# Initialize books list
books = load_books()

# Function to add a book
def add_book(title, author, year, genre, read_status):
    books.append({"title": title, "author": author, "year": year, "genre": genre, "read_status": read_status})
    save_books(books)

# Function to remove a book
def remove_book(title):
    global books
    books = [book for book in books if book["title"].lower() != title.lower()]
    save_books(books)

# Function to search for books
def search_books(keyword):
    return [book for book in books if keyword.lower() in book["title"].lower() or keyword.lower() in book["author"].lower()]

# Function to display statistics
def get_statistics():
    total_books = len(books)
    read_books = sum(1 for book in books if book["read_status"])
    percentage_read = (read_books / total_books * 100) if total_books > 0 else 0
    return total_books, round(percentage_read, 2)

# Streamlit UI
st.set_page_config(page_title="Library Manager", layout="wide")
st.title("📚 Library Management System")

menu = st.sidebar.radio("Menu", ["Add Book", "Remove Book", "Search Book", "Display All Books", "Statistics"])

if menu == "Add Book":
    st.subheader("📖 Add a New Book")
    title = st.text_input("Title")
    author = st.text_input("Author")
    year = st.number_input("Publication Year", min_value=0, format="%d")
    genre = st.text_input("Genre")
    read_status = st.checkbox("read")
    read_status = st.checkbox("unread")
    read_status = st.checkbox("middle of reading")

    if st.button("Add Book"):
        if title and author:
            add_book(title, author, year, genre, read_status)
            st.success(f"Book '{title}' added successfully!")
        else:
            st.error("Title and Author are required!")

elif menu == "Remove Book":
    st.subheader("🗑️ Remove a Book")
    title = st.text_input("Enter book title to remove")
    if st.button("Remove"):
        remove_book(title)
        st.success(f"Book '{title}' removed successfully!")

elif menu == "Search Book":
    st.subheader("🔍 Search for a Book")
    keyword = st.text_input("Enter title or author name")
    if st.button("Search"):
        results = search_books(keyword)
        if results:
            for book in results:
                st.write(f"📖 **{book['title']}** by {book['author']} ({book['year']}) - Genre: {book['genre']} - {'✅ Read' if book['read_status'] else '❌ Unread'}")
        else:
            st.warning("No matching books found.")

elif menu == "Display All Books":
    st.subheader("📚 All Books in Library")
    if books:
        for book in books:
            st.write(f"📖 **{book['title']}** by {book['author']} ({book['year']}) - Genre: {book['genre']} - {'✅ Read' if book['read_status'] else '❌ Unread'}")
    else:
        st.info("No books in the library.")

elif menu == "Statistics":
    st.subheader("📊 Library Statistics")
    total_books, percentage_read = get_statistics()
    st.write(f"📚 Total Books: **{total_books}**")
    st.write(f"✅ Percentage Read: **{percentage_read}%**")
