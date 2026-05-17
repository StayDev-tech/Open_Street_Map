package gestion2;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;
import java.io.IOException;
import java.sql.*;
import gestion.connexion;

@WebServlet("/Logservelet")
public class Logservelet extends HttpServlet {
    private static final long serialVersionUID = 1L;

    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        String username = request.getParameter("username");
        String password = request.getParameter("password");

        try {
            Connection conn = connexion.getConnection();
            String sql = "SELECT * FROM utilisateurs WHERE username = ? AND password = ?";
            PreparedStatement ps = conn.prepareStatement(sql);
            ps.setString(1, username);
            ps.setString(2, password);

            ResultSet rs = ps.executeQuery();

            if (rs.next()) {
                // Crée la session Java
                HttpSession session = request.getSession();
                session.setAttribute("user", username);

                // Redirige vers Flask en passant le username
                String flaskUrl = "http://localhost:5000/auth?user=" 
                                  + java.net.URLEncoder.encode(username, "UTF-8");
                response.sendRedirect(flaskUrl);

            } else {
                response.sendRedirect("Login_pg.jsp?erreur=1");
            }

            ps.close();
            conn.close();

        } catch (Exception e) {
            e.printStackTrace();
            response.sendRedirect("Login_pg.jsp?erreur=2");
        }
    }
}