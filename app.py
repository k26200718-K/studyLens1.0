import streamlit as st

st.set_page_config(page_title="StudyLens", page_icon="📚", layout="wide")

st.title("StudyLens")
st.caption("Learn in English - All in One")

topic_input = st.text_input("What do you want to learn?", placeholder="Type: Python or C or Java")

if not topic_input:
    st.info("Type Python or C or Java above to start.")
else:
    topic = topic_input.lower()

    if topic not in ["python", "c", "java"]:
        st.warning("Please type Python or C or Java.")
    else:
        st.success("Showing " + topic_input + " in English")

        tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["Understand", "Watch", "Practice", "Quiz", "Explore", "Learning Path"])

        with tab1:
            st.header("Understand")
            if topic == "python":
                st.markdown("1. Python is an easy and powerful language.")
                st.markdown("2. It was created in 1991 by Guido van Rossum.")
                st.markdown("3. Its code is short and looks like English.")
                st.markdown("4. It is used for AI, Web, Data and Apps.")
                st.markdown("5. It is the best language for beginners.")
            if topic == "c":
                st.markdown("1. C is an old and fast language.")
                st.markdown("2. It was created in 1972 by Dennis Ritchie.")
                st.markdown("3. In C, you must declare the type of variable.")
                st.markdown("4. OS and Games are made in C.")
                st.markdown("5. C teaches you the basics of programming.")
            if topic == "java":
                st.markdown("1. Java is a popular language.")
                st.markdown("2. It was created in 1995 by James Gosling.")
                st.markdown("3. Java is an Object Oriented language.")
                st.markdown("4. Android Apps are made in Java.")
                st.markdown("5. Big companies use Java for large software.")

        with tab2:
            st.header("Watch")
            if topic == "python":
                st.link_button("Watch on YouTube", "https://www.youtube.com/results?search_query=python+tutorial+for+beginners")
            if topic == "c":
                st.link_button("Watch on YouTube", "https://www.youtube.com/results?search_query=c+programming+tutorial+for+beginners")
            if topic == "java":
                st.link_button("Watch on YouTube", "https://www.youtube.com/results?search_query=java+tutorial+for+beginners")

        with tab3:
            st.header("Practice - 5 Questions")
            if topic == "python":
                st.markdown("1. Print your name 5 times using for loop.")
                st.markdown("2. Make a function to add two numbers.")
                st.markdown("3. Write a program to check even or odd.")
                st.markdown("4. Print numbers from 1 to 10.")
                st.markdown("5. Make a function to find the largest of two numbers.")
            if topic == "c":
                st.markdown("1. Print numbers from 1 to 10 using for loop.")
                st.markdown("2. Make a function to add two numbers.")
                st.markdown("3. Write a program to check even or odd.")
                st.markdown("4. Print table of 5.")
                st.markdown("5. Find the largest of three numbers.")
            if topic == "java":
                st.markdown("1. Print Hello 5 times.")
                st.markdown("2. Make a method to add two numbers.")
                st.markdown("3. Check if number is positive or negative.")
                st.markdown("4. Print numbers from 1 to 10.")
                st.markdown("5. Make a method to find the largest of two numbers.")
            ans = st.text_area("Write your answers here - Q1 to Q5")
            if st.button("Submit Practice"):
                if ans.strip() == "":
                    st.warning("Please write something first.")
                else:
                    st.success("Good job! Practice submitted.")

        with tab4:
            st.header("Quiz - 5 Questions")
            score = 0
            if topic == "python":
                q1 = st.radio("1. How to print in Python?", ["print()", "echo()", "printf()"])
                q2 = st.radio("2. Which is correct variable?", ["x = 10", "int x = 10", "var x = 10"])
                q3 = st.radio("3. What is the output of range(5)?", ["0 to 4", "1 to 5", "0 to 5"])
                q4 = st.radio("4. How to define function in Python?", ["def", "function", "func"])
                q5 = st.radio("5. Python was created in which year?", ["1991", "1972", "1995"])
                if st.button("Check Quiz"):
                    if q1 == "print()":
                        score = score + 1
                    if q2 == "x = 10":
                        score = score + 1
                    if q3 == "0 to 4":
                        score = score + 1
                    if q4 == "def":
                        score = score + 1
                    if q5 == "1991":
                        score = score + 1
                    st.success("Your Score: " + str(score) + " / 5")
            if topic == "c":
                q1 = st.radio("1. How to print in C?", ["printf()", "print()", "echo()"])
                q2 = st.radio("2. Which is correct in C?", ["int age = 20;", "age = 20", "int age = 20"])
                q3 = st.radio("3. C was created in which year?", ["1972", "1991", "1995"])
                q4 = st.radio("4. Which loop is in C?", ["for", "foreach", "loop"])
                q5 = st.radio("5. Who created C?", ["Dennis Ritchie", "Guido van Rossum", "James Gosling"])
                if st.button("Check Quiz"):
                    if q1 == "printf()":
                        score = score + 1
                    if q2 == "int age = 20;":
                        score = score + 1
                    if q3 == "1972":
                        score = score + 1
                    if q4 == "for":
                        score = score + 1
                    if q5 == "Dennis Ritchie":
                        score = score + 1
                    st.success("Your Score: " + str(score) + " / 5")
            if topic == "java":
                q1 = st.radio("1. How to print in Java?", ["System.out.println", "printf()", "print()"])
                q2 = st.radio("2. Java was created in which year?", ["1995", "1991", "1972"])
                q3 = st.radio("3. Who created Java?", ["James Gosling", "Dennis Ritchie", "Guido van Rossum"])
                q4 = st.radio("4. Java is which type?", ["Object Oriented", "Procedural", "Functional"])
                q5 = st.radio("5. Which is used for Android?", ["Java", "C", "Python"])
                if st.button("Check Quiz"):
                    if q1 == "System.out.println":
                        score = score + 1
                    if q2 == "1995":
                        score = score + 1
                    if q3 == "James Gosling":
                        score = score + 1
                    if q4 == "Object Oriented":
                        score = score + 1
                    if q5 == "Java":
                        score = score + 1
                    st.success("Your Score: " + str(score) + " / 5")

        with tab5:
            st.header("Explore")
            st.markdown("More to explore for " + topic_input)
            st.markdown("- Google: Tutorial")
            st.markdown("- YouTube: Full course")
            st.markdown("- Practice on HackerRank and CodeChef")

        with tab6:
            st.header("Learning Path")
            st.markdown("Step 1: Introduction")
            st.markdown("Step 2: Variables")
            st.markdown("Step 3: Loops")
            st.markdown("Step 4: Functions")
            st.markdown("Step 5: Practice")
            st.progress(20)
            st.markdown("Start from Step 1 and go one by one.")