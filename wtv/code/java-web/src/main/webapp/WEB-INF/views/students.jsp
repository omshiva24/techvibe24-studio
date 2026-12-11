<%@ page contentType="text/html;charset=UTF-8" %>
<%@ taglib prefix="c" uri="jakarta.tags.core" %>
<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>Students</title><link rel="stylesheet" href="style.css"></head>
<body>
<main class="box">
  <h1>Registered Students</h1>
  <c:if test="${not empty sessionScope.lastAdded}">
    <p class="ok">Last added in your session: <c:out value="${sessionScope.lastAdded}"/></p>
  </c:if>
  <table>
    <tr><th>Roll</th><th>Name</th><th>Branch</th><th>CGPA</th></tr>
    <c:forEach var="s" items="${students}">
      <tr><td>${s.roll}</td><td><c:out value="${s.name}"/></td><td>${s.branch}</td><td>${s.cgpa}</td></tr>
    </c:forEach>
  </table>
  <p>Total: ${students.size()} students · <a href="./">Add another</a></p>
</main>
</body>
</html>
