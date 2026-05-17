package gestion2;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;

// On importe la classe connexion qui est dans le package gestion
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

        try {
        	//Etabli la connection 
            
            Connection con = connexion.getConnection();
            
            //On passse a la requette
            
            String sql = "INSERT INTO utilisateurs (nom, username, email, password) VALUES (?, ?, ?, ?)";
            PreparedStatement ps = con.prepareStatement(sql);
            
            ps.setString(1, nom);
            ps.setString(2, username);
            ps.setString(3, email);
            ps.setString(4, password);

            int resultat = ps.executeUpdate();

            if (resultat > 0) {
               
                response.sendRedirect("Login_pg.jsp");
            } else {
                response.getWriter().println("Erreur d'insertion.");
            }

            ps.close();
            con.close();
            
        } catch (Exception e) {
            e.printStackTrace();
            response.getWriter().println("Erreur : " + e.getMessage());
        }
    }
}