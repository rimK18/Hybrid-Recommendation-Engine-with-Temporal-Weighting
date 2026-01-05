import pandas as pd
import streamlit as st
import requests

st.markdown(
    """
    <style>
    /* Apply background color to the main container */
    [data-testid="stAppViewContainer"] {
        background-color: #001f3f; /* Dark blue */
    }
    </style>
    """,
    unsafe_allow_html=True
)

def get_google_books_cover(title):
    """
    Récupère la couverture du livre depuis Google Books API en fonction du titre.
    """
    url = f"https://www.googleapis.com/books/v1/volumes?q=intitle:{title}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            if "items" in data:
                return data["items"][0]["volumeInfo"].get("imageLinks", {}).get("thumbnail", "https://via.placeholder.com/150")
    except Exception:
        pass
    return "https://via.placeholder.com/150"


def get_open_library_cover(isbn):
    """
   Récupère la couverture du livre depuis Open Library API en fonction de l'ISBN.
    """
    if isbn:
        return f"https://covers.openlibrary.org/b/isbn/{isbn}-L.jpg"
    return "https://via.placeholder.com/150"

submission_df = pd.read_csv("final_recommendations.csv")
items_df = pd.read_csv("items.csv")
interactions_train_df = pd.read_csv("interactions_train.csv")
submission_df.columns = submission_df.columns.str.strip()
items_df.columns = items_df.columns.str.strip()


st.title("📚 University Library Book Recommender 🎓")


st.sidebar.title("Navigation")
st.sidebar.image("photo.jpeg", use_container_width=True)
page = st.sidebar.radio("Go to", ["Home", "Recommendations", "History", "Feedback", "Analytics", "Game"])

if page == "Home":
    st.header("Explore the Most Popular Books!")
    st.write("Discover the top-consumed items in the library system below.")

   
    st.subheader("Search for a Book")
    search_query = st.text_input("Enter a book title or keyword:")

    if search_query:
        search_results = items_df[items_df['Title'].str.contains(search_query, case=False, na=False)]

        if search_results.empty:
            st.warning("No results found for your search query.")
        else:
            st.write(f"Found {len(search_results)} results:")
            for idx, row in search_results.iterrows():
                title = row.get('Title', "Unknown Title")
                isbn = row.get('ISBN', None)
                cover_url = get_open_library_cover(isbn) if isbn else get_google_books_cover(title)
                subject = row.get('Subjects', "Infos à venir")

                with st.container():
                    cols = st.columns([1, 3])
                    with cols[0]:
                        st.image(cover_url, width=100)
                    with cols[1]:
                        st.markdown(f"### {title}")
                        st.markdown(f"**Subjects:** {subject}")

    
    top_items = (
        interactions_train_df['i']
        .value_counts()
        .head(10)
        .index.tolist()
    )

    top_items_data = items_df[items_df['i'].isin(top_items)]

    if "carousel_index" not in st.session_state:
        st.session_state.carousel_index = 0


    nav_cols = st.columns([1, 8, 1])
    with nav_cols[0]:
        if st.button("⬅️", key="prev"):
            st.session_state.carousel_index = (st.session_state.carousel_index - 1) % len(top_items)
    with nav_cols[2]:
        if st.button("➡️", key="next"):
            st.session_state.carousel_index = (st.session_state.carousel_index + 1) % len(top_items)

    
    start_idx = st.session_state.carousel_index
    visible_items = top_items[start_idx:start_idx + 5]

    cols = st.columns(5, gap="medium")
    for idx, (col, item_id) in enumerate(zip(cols, visible_items)):
        item_data = top_items_data[top_items_data['i'] == item_id]
        if not item_data.empty:
            title = item_data.iloc[0].get('Title', f"Book {item_id}")
            isbn = item_data.iloc[0].get('ISBN', None)
            cover_url = get_open_library_cover(isbn) if isbn else get_google_books_cover(title)
            subject = item_data.iloc[0].get('Subjects', "Infos à venir")

            with col:
                
                st.image(cover_url, use_container_width=True, caption=f"**{title}**")
                if st.button(f"ℹ️ {title[:10]}", key=f"details-{item_id}"):
                    st.session_state.selected_item = item_id
                if st.button(f"Show Meta {title[:10]}", key=f"meta-{item_id}"):
                    st.session_state.show_meta_item = item_id

    
    if "selected_item" in st.session_state:
        selected_item_id = st.session_state.selected_item
        selected_item_data = top_items_data[top_items_data['i'] == selected_item_id]
        if not selected_item_data.empty:
            selected_title = selected_item_data.iloc[0]['Title']
            selected_subject = selected_item_data.iloc[0]['Subjects']
            selected_cover = get_open_library_cover(selected_item_data.iloc[0].get('ISBN'))

            with st.container():
                st.markdown("---")
                st.markdown(f"## {selected_title}")
                st.image(selected_cover, width=200)
                st.markdown(f"**Subjects:** {selected_subject}")
                st.markdown("📘 Additional details about this item...")


    if "show_meta_item" in st.session_state:
        show_meta_item_id = st.session_state.show_meta_item
        meta_item_data = top_items_data[top_items_data['i'] == show_meta_item_id]
        if not meta_item_data.empty:
            meta_title = meta_item_data.iloc[0]['Title']
            meta_subject = meta_item_data.iloc[0]['Subjects']
            meta_cover = get_open_library_cover(meta_item_data.iloc[0].get('ISBN'))

            with st.container():
                st.markdown("---")
                st.markdown(f"## Metadata for {meta_title}")
                st.image(meta_cover, width=200)
                for col_name, col_value in meta_item_data.iloc[0].items():
                    st.markdown(f"**{col_name}:** {col_value}")

elif page == "Recommendations":
    st.header("Your Book Recommendations")
    user_id = st.text_input("Enter your User ID:", value="0")
    if st.button("Get Recommendations"):
        user_recs = submission_df[submission_df['user_id'] == int(user_id)]
        if user_recs.empty:
            st.warning("No recommendations found for this user.")
        else:
            recs = user_recs.iloc[0]['recommendation'].split()
            st.subheader(f"Top Recommendations for User {user_id}:")
            for idx, book_id in enumerate(recs, start=1):
                item_row = items_df[items_df['i'] == int(book_id)]
                if not item_row.empty:
                    title = item_row.iloc[0].get('Title', f"Book {book_id}")
                    isbn = item_row.iloc[0].get('ISBN', None)
                    cover_url = get_open_library_cover(isbn) if isbn else get_google_books_cover(title)
                    subject = item_row.iloc[0].get('Subjects', "Infos à venir")
                else:
                    title = f"Book {book_id}"
                    cover_url = "https://via.placeholder.com/150"
                    subject = "Infos à venir"

                with st.container():
                    cols = st.columns([1, 3])
                    with cols[0]:
                        st.image(cover_url, width=100)
                    with cols[1]:
                        st.markdown(f"### {title}")
                        st.markdown(f"**Subjects:** {subject}")

elif page == "History":
    st.header("Your Viewing History")

    if interactions_train_df is None or items_df is None:
        st.error("Les fichiers nécessaires ne sont pas chargés.")
    elif 'u' not in interactions_train_df.columns or 'i' not in interactions_train_df.columns:
        st.error("Les colonnes 'u' ou 'i' sont introuvables dans 'interactions_train.csv'.")
    elif 'i' not in items_df.columns or 'Subjects' not in items_df.columns:
        st.error("Les colonnes 'i' ou 'Subjects' sont introuvables dans 'items.csv'.")
    else:
        user_id = st.text_input("Enter your User ID (u):", value="0")
        if st.button("Get History"):
            try:
                user_history = interactions_train_df[interactions_train_df['u'] == int(user_id)]

                if user_history.empty:
                    st.warning("No history found for this user.")
                else:
                    st.subheader(f"Viewing History for User {user_id}:")

                    user_history = user_history.sort_values(by='t', ascending=False)
                    history_data = []

                    for idx, row in user_history.iterrows():
                        item_id = row['i']
                        timestamp = row['t']

                        item_row = items_df[items_df['i'] == int(item_id)]
                        if not item_row.empty:
                            title = item_row.iloc[0].get('Title', f"Book {item_id}")
                            subject = item_row.iloc[0].get('Subjects', "Infos à venir")
                            isbn = item_row.iloc[0].get('ISBN', None)
                            cover_url = get_open_library_cover(isbn) if isbn else get_google_books_cover(title)
                        else:
                            title = f"Book {item_id}"
                            cover_url = "https://via.placeholder.com/150"
                            subject = "Infos à venir"

                        history_data.append({'Title': title, 'Subject': subject, 'Timestamp': timestamp})

                        with st.container():
                            cols = st.columns([1, 3])
                            with cols[0]:
                                st.image(cover_url, width=100)
                            with cols[1]:
                                st.markdown(f"### {title}")
                                st.markdown(f"**Subjects:** {subject}")
                                st.caption(f"Viewed on: {pd.to_datetime(timestamp, unit='s').strftime('%Y-%m-%d %H:%M:%S')}")

                    history_df = pd.DataFrame(history_data)
                    st.download_button("Download History as CSV", data=history_df.to_csv(index=False), file_name="history.csv")
            except ValueError:
                st.error("Veuillez entrer un identifiant utilisateur valide.")

elif page == "Feedback":
    st.header("Help Us Improve")
    st.write("Provide feedback to help us enhance your experience.")
    feedback = st.text_area("Your Feedback", placeholder="Type your feedback here...")
    if st.button("Submit Feedback"):
        st.success("Thank you for your feedback!")

elif page == "Analytics":
    st.header("Platform Analytics Dashboard")
    st.write("Visualize key statistics and trends in library usage.")

    genre_counts = items_df['Subjects'].value_counts().head(10)
    st.bar_chart(genre_counts)

elif page == "Game":
    st.header("📚 Book Quiz Game")
    st.write("Test your knowledge with quiz questions!")

    
    quiz_data = [
        {
            "question": "Who wrote *To Kill a Mockingbird*?",
            "options": ["Harper Lee", "Mark Twain", "J.K. Rowling", "F. Scott Fitzgerald"],
            "answer": "Harper Lee"
        },
        {
            "question": "In what year was *1984* by George Orwell published?",
            "options": ["1920", "1949", "1954", "1965"],
            "answer": "1949"
        },
        {
            "question": "What is the name of the magical school in the Harry Potter series?",
            "options": ["Hogwarts", "Beauxbatons", "Durmstrang", "Ilvermorny"],
            "answer": "Hogwarts"
        }
    ]

    
    import random
    if "current_question" not in st.session_state:
        st.session_state.current_question = random.choice(quiz_data)

    current_question = st.session_state.current_question

    
    st.write(f"**Question:** {current_question['question']}")
    selected_option = st.radio("Select your answer:", current_question["options"])

    if st.button("Submit Answer"):
        if selected_option == current_question["answer"]:
            st.success("✅ Correct!")
        else:
            st.error(f"❌ Wrong! The correct answer is: {current_question['answer']}")

        
        st.session_state.current_question = random.choice(quiz_data)


