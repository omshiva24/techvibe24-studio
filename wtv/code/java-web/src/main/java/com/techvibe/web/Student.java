package com.techvibe.web;

import java.io.Serializable;

// JavaBean used by the servlets, the session and the JSP page
public class Student implements Serializable {
    private String roll, name, branch;
    private double cgpa;

    public Student() { }
    public Student(String roll, String name, String branch, double cgpa) {
        this.roll = roll; this.name = name; this.branch = branch; this.cgpa = cgpa;
    }
    public String getRoll() { return roll; }        public void setRoll(String roll) { this.roll = roll; }
    public String getName() { return name; }        public void setName(String name) { this.name = name; }
    public String getBranch() { return branch; }    public void setBranch(String branch) { this.branch = branch; }
    public double getCgpa() { return cgpa; }        public void setCgpa(double cgpa) { this.cgpa = cgpa; }
}
