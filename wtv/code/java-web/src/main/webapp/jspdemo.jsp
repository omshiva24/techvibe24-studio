<%-- JSP comment: not sent to the browser --%>
<%@ page import="java.time.LocalDate" contentType="text/html;charset=UTF-8" %>
<%!
    // Declaration: becomes a field / method of the generated servlet class
    private int hits = 0;
    private String grade(double m) { return m >= 90 ? "O" : m >= 80 ? "A+" : "A"; }
%>
<% hits++;  /* Scriptlet: Java code that runs on every request */ %>
<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>JSP elements</title></head>
<body>
  <h2>JSP elements demo</h2>
  <p>Expression: today is <%= LocalDate.of(2026, 12, 11) %></p>
  <p>Declaration + scriptlet: this page was hit <%= hits %> time(s)</p>
  <p>Method from a declaration: grade(86) = <%= grade(86) %></p>
  <p>Implicit objects: method=<%= request.getMethod() %>,
     server=<%= application.getServerInfo().split("/")[0] %>,
     session new=<%= session.isNew() %></p>
  <jsp:useBean id="st" class="com.techvibe.web.Student" scope="page"/>
  <jsp:setProperty name="st" property="name" value="Riya Sharma"/>
  <jsp:setProperty name="st" property="cgpa" value="9.1"/>
  <p>Bean via standard actions: <jsp:getProperty name="st" property="name"/>, cgpa
     <jsp:getProperty name="st" property="cgpa"/></p>
  <p>Expression Language: ${param.city == null ? "no city given" : param.city}</p>
</body>
</html>
