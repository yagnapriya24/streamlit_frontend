import streamlit as st
import requests as req

st.set_page_config("Student Management ", page_icon = "👩‍💼")

st.title("Student Management Web Application")

API_URL = "https://fast-api-m1pj.onrender.com"  # Replace with your actual API URL

with st.sidebar:
    st.subheader("Student Management")
    option = st.selectbox("Choose your option", ["View_All_Students","View_single_Student", "Add_a_Student", "Update_a_Student", "Delete_a_Student"], index = None)

if option == "View_single_Student":
    st.subheader("View Single Student")
    student_id = st.number_input("Enter Student ID", value=1, step=1, min_value=1, max_value=1000)
    if st.button("Submit"):
        response = req.get(f"{API_URL}/get_single_student_by_id/{student_id}")
        if response.status_code == 200:
            st.write(response.json())
        else:
            st.error(response.status_code)
            st.error(response.text)
    
elif option == "View_All_Students":
    st.subheader("View All Students")
    if st.button("Submit"):
        response = req.get(f"{API_URL}/get_all_students")
        if response.status_code == 200:
            st.write(response.json())
        else:
            st.error(response.status_code)
            st.error(response.text)
    
elif option == "Add_a_Student":
    st.subheader("Add a Student")
    name = st.text_input("Enter student name")
    course = st.text_input("Enter course")
    student_id = st.number_input("Enter student ID", value=1, step=1, min_value=1, max_value=100)
    if st.button("Submit"):
        response = req.post(f"{API_URL}/add_student", json={"name": name, "course": course, "studentid": student_id})
        if response.status_code == 200:
            st.success(response.json())
        else:
            st.error(response.status_code)
            st.error(response.text)
    
elif option == 'Update_a_Student':
    st.subheader("Update a Student")
    student_id = st.number_input("enter student_id number",value=1,step=1,min_value=1,max_value=100)
    name = st.text_input("enter name :")
    course = st.text_input("enter course")
    if st.button("submit"):
        response = req.put(f"{API_URL}/update_student_Details_by_id/{student_id}",params={
        "student_id": student_id,
        "name": name,
        "course": course })
        if response.status_code == 200: 
            st.success(response.json())
        else:
            st.error(response.status_code)
            st.error(response.text)

elif option == 'Delete_a_Student':
    st.subheader("Delete a Student")
    student_id = st.number_input("enter student_id number",value=1,step=1,min_value=1,max_value=100)
    if st.button("submit"):
            response = req.delete(f"{API_URL}/delete_student_Details_by_id", params={"student_id": student_id})
            if response.status_code == 200: 
                st.success(response.json())
            else:
                st.error(response.status_code)
                st.error(response.text)
