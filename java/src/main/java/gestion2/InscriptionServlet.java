package gestion2;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;

// On importe les classes du package gestion
import gestion.PasswordUtil;
import gestion.connexion;
import java.sql.*;

@WebServlet("/InscriptionServlet")
public class InscriptionServlet extends HttpServlet {
    private static final long serialVersionUID = 1L;

    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {

        // Récupération des données
        String nom = request.getParameter("nom");
        String username = request.getParameter("username");
        String email = request.getParameter("email");
        String password = request.getParameter("password");

        String sql = "INSERT INTO utilisateurs (nom, username, email, password) VALUES (?, ?, ?, ?)";

        try (Connection con = connexion.getConnection();
             PreparedStatement ps = con.prepareStatement(sql)) {

            ps.setString(1, nom);
            ps.setString(2, username);
            ps.setString(3, email);
            // Le mot de passe n'est jamais enregistré en clair
            ps.setString(4, PasswordUtil.hash(password));

            if (ps.executeUpdate() > 0) {
                response.sendRedirect("Login_pg.jsp?inscrit=1");
            } else {
                response.getWriter().println("Erreur d'insertion.");
            }

        } catch (Exception e) {
            e.printStackTrace();
            response.getWriter().println("Erreur : " + e.getMessage());
        }
    }
}
