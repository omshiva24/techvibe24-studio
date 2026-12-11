<%@ page contentType="text/html;charset=UTF-8" %>
<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>Student Registration</title><link rel="stylesheet" href="style.css"></head>
<body>
<main class="box">
  <h1>Student Registration</h1>
  <% if (request.getAttribute("error") != null) { %>
    <p class="err"><%= request.getAttribute("error") %></p>
  <% } %>
  <form action="register" method="post">
    <label>Roll no <input name="roll" required></label>
    <label>Name <input name="name" required></label>
    <label>Branch
      <select name="branch"><option>CSE</option><option>IT</option><option>ECE</option></select>
    </label>
    <label>CGPA <input name="cgpa" type="number" step="0.01" min="0" max="10" required></label>
    <button>Register</button>
  </form>
  <p><a href="students">View all students</a> · <a href="jspdemo.jsp">JSP elements demo</a></p>
</main>
</body>
</html>
