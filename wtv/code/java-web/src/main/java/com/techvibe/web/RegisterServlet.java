package com.techvibe.web;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.*;
import java.io.IOException;
import java.sql.SQLException;

// Controller: reads the HTML form (POST), validates, saves with JDBC, then redirects
@WebServlet("/register")
public class RegisterServlet extends HttpServlet {
    @Override
    protected void doPost(HttpServletRequest req, HttpServletResponse res) throws ServletException, IOException {
        String roll = req.getParameter("roll"), name = req.getParameter("name");
        String branch = req.getParameter("branch"), cgpaText = req.getParameter("cgpa");
        try {
            double cgpa = Double.parseDouble(cgpaText);
            if (roll == null || roll.isBlank() || name == null || name.length() < 3 || cgpa < 0 || cgpa > 10)
                throw new IllegalArgumentException("Please fill every field correctly");
            DB.add(new Student(roll.trim(), name.trim(), branch, cgpa));
            HttpSession session = req.getSession();                   // session tracking
            session.setAttribute("lastAdded", name.trim());
            res.sendRedirect(req.getContextPath() + "/students");     // client-side redirect (new request)
        } catch (IllegalArgumentException e) {            // NumberFormatException is one of these
            req.setAttribute("error", e instanceof NumberFormatException ? "CGPA must be a number" : e.getMessage());
            req.getRequestDispatcher("/index.jsp").forward(req, res);  // server-side forward (same request)
        } catch (SQLException e) {
            req.setAttribute("error", "Roll number already exists");
            req.getRequestDispatcher("/index.jsp").forward(req, res);
        }
    }
}
