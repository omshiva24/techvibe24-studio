package com.techvibe.web;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;
import java.io.*;

// Life cycle demo: init() once, service()/doGet() per request, destroy() at shutdown
@WebServlet(urlPatterns = "/hello", loadOnStartup = 1)
public class HelloServlet extends HttpServlet {
    private int requests = 0;

    @Override
    public void init() throws ServletException {
        log("HelloServlet init() called once");
    }

    @Override
    protected void doGet(HttpServletRequest req, HttpServletResponse res) throws IOException {
        requests++;
        String name = req.getParameter("name");                      // ?name=Riya
        if (name == null || name.isBlank()) name = "Guest";
        res.setContentType("text/html;charset=UTF-8");
        PrintWriter out = res.getWriter();
        out.println("<h1>Hello, " + escape(name) + "!</h1>");
        out.println("<p>Request number " + requests + " handled by the same servlet object.</p>");
        out.println("<p>Method: " + req.getMethod() + ", URI: " + req.getRequestURI() + "</p>");
    }

    @Override
    public void destroy() {
        log("HelloServlet destroy() called, served " + requests + " requests");
    }

    static String escape(String s) {
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\"", "&quot;");
    }
}
