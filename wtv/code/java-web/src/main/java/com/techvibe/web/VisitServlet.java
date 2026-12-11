package com.techvibe.web;

import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;
import java.io.*;

// Session tracking: HttpSession counter + a cookie + URL rewriting + hidden form field
@WebServlet("/visits")
public class VisitServlet extends HttpServlet {
    @Override
    protected void doGet(HttpServletRequest req, HttpServletResponse res) throws IOException {
        HttpSession session = req.getSession();                       // creates one if needed
        Integer count = (Integer) session.getAttribute("count");
        count = (count == null) ? 1 : count + 1;
        session.setAttribute("count", count);

        String theme = "light";                                       // read a cookie
        if (req.getCookies() != null)
            for (Cookie c : req.getCookies()) if (c.getName().equals("theme")) theme = c.getValue();
        if (req.getParameter("theme") != null) {                       // write a cookie
            theme = req.getParameter("theme").equals("dark") ? "dark" : "light";
            Cookie c = new Cookie("theme", theme);
            c.setMaxAge(7 * 24 * 60 * 60);                             // 7 days, in seconds
            c.setHttpOnly(true);
            res.addCookie(c);
        }
        res.setContentType("text/html;charset=UTF-8");
        PrintWriter out = res.getWriter();
        out.println("<p>Visits in this session: " + count + "</p>");
        out.println("<p>Session id: " + session.getId().substring(0, 8) + "..., new: " + session.isNew() + "</p>");
        out.println("<p>Theme cookie: " + theme + "</p>");
        out.println("<a href='" + res.encodeURL("visits") + "'>URL rewriting link</a>");
        out.println("<form><input type='hidden' name='step' value='2'><button>Hidden field</button></form>");
    }
}
