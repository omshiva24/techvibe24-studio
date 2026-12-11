package com.techvibe.web;

import jakarta.servlet.*;
import jakarta.servlet.annotation.WebFilter;
import java.io.IOException;

// Filter: runs before and after every request (logging, login checks, compression...)
@WebFilter("/*")
public class LogFilter implements Filter {
    @Override
    public void doFilter(ServletRequest req, ServletResponse res, FilterChain chain) throws IOException, ServletException {
        long start = System.nanoTime();
        chain.doFilter(req, res);                                      // pass on to the servlet / JSP
        long ms = (System.nanoTime() - start) / 1_000_000;
        req.getServletContext().log("FILTER " + ((jakarta.servlet.http.HttpServletRequest) req).getRequestURI() + " took " + ms + " ms");
    }
}
