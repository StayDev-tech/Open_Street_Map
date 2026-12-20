package gestion2;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;
import java.io.IOException;
import java.sql.*;
import gestion.PasswordUtil;
import gestion.TokenUtil;
import gestion.connexion;

@WebServlet("/Logservelet")
public class Logservelet extends HttpServlet {
    private static final long serialVersionUID = 1L;

    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        String username = request.getParameter("username");
        String password = request.getParameter("password");

        try (Connection conn = connexion.getConnection()) {

            if (!checkPassword(conn, username, password)) {
                response.sendRedirect("Login_pg.jsp?erreur=1");
                return;
            }

            // Crée la session Java
            HttpSession session = request.getSession();
            session.setAttribute("user", username);

            // Redirige vers Flask avec un jeton signé
            response.sendRedirect(TokenUtil.flaskLoginUrl(username));

        } catch (Exception e) {
            e.printStackTrace();
            response.sendRedirect("Login_pg.jsp?erreur=2");
        }
    }

    private boolean checkPassword(Connection conn, String username, String password) throws SQLException {
        String stored;
        try (PreparedStatement ps = conn.prepareStatement(
                "SELECT password FROM utilisateurs WHERE username = ?")) {
            ps.setString(1, username);
            try (ResultSet rs = ps.executeQuery()) {
                if (!rs.next()) {
                    return false;
                }
                stored = rs.getString("password");
            }
        }

        if (PasswordUtil.isHashed(stored)) {
            return PasswordUtil.verify(password, stored);
        }

        // Ancien compte avec mot de passe en clair : on vérifie, puis on le remplace par un hash.
        if (stored == null || !stored.equals(password)) {
            return false;
        }
        try (PreparedStatement ps = conn.prepareStatement(
                "UPDATE utilisateurs SET password = ? WHERE username = ?")) {
            ps.setString(1, PasswordUtil.hash(password));
            ps.setString(2, username);
            ps.executeUpdate();
        } catch (SQLException e) {
            // Par exemple si la colonne password est trop courte (voir README).
            e.printStackTrace();
        }
        return true;
    }
}
