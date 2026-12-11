package com.techvibe.web;

import java.sql.*;
import java.util.*;

// JDBC helper. For MySQL use: jdbc:mysql://localhost:3306/portal  (+ the MySQL Connector/J jar)
public class DB {
    private static final String URL = "jdbc:h2:mem:portal;DB_CLOSE_DELAY=-1";

    static {
        try {
            Class.forName("org.h2.Driver");                           // step 1: load the driver (MySQL: com.mysql.cj.jdbc.Driver)
        } catch (ClassNotFoundException e) { throw new RuntimeException("JDBC driver jar missing", e); }
        try (Connection c = get(); Statement st = c.createStatement()) {
            st.executeUpdate("CREATE TABLE IF NOT EXISTS students (roll VARCHAR(20) PRIMARY KEY, "
                    + "name VARCHAR(60) NOT NULL, branch VARCHAR(10), cgpa DECIMAL(4,2))");
        } catch (SQLException e) { throw new RuntimeException(e); }
    }

    public static Connection get() throws SQLException {
        return DriverManager.getConnection(URL, "sa", "");          // step 2: open a connection
    }

    public static void add(Student s) throws SQLException {
        String sql = "INSERT INTO students (roll, name, branch, cgpa) VALUES (?, ?, ?, ?)";
        try (Connection c = get(); PreparedStatement ps = c.prepareStatement(sql)) {
            ps.setString(1, s.getRoll());  ps.setString(2, s.getName());
            ps.setString(3, s.getBranch()); ps.setDouble(4, s.getCgpa());
            ps.executeUpdate();                                         // INSERT / UPDATE / DELETE
        }
    }

    public static List<Student> all() throws SQLException {
        List<Student> list = new ArrayList<>();
        try (Connection c = get(); Statement st = c.createStatement();
             ResultSet rs = st.executeQuery("SELECT * FROM students ORDER BY cgpa DESC")) {
            while (rs.next())                                           // move the cursor row by row
                list.add(new Student(rs.getString("roll"), rs.getString("name"),
                                     rs.getString("branch"), rs.getDouble("cgpa")));
        }
        return list;
    }
}
