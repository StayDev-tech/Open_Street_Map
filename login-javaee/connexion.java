package gestion;

import java.sql.Connection;
import java.sql.DriverManager;

public class connexion {
    
    public static Connection getConnection() {
        try {
            // Le "pilote" (driver) pour MySQL
            Class.forName("com.mysql.cj.jdbc.Driver");
            
            // Connexion à TA base de données
            return DriverManager.getConnection(
                    "jdbc:mysql://localhost:3306/geouni_db", 
                    "root", 
                    ""
            );
        } catch (Exception E) {
            // Affiche l'erreur si la connexion échoue
            E.printStackTrace();
            return null;
        }
    }

    // Le main sert juste à TESTER si la connexion marche
    public static void main(String[] args) {
        if (getConnection() != null) {
            System.out.println("Connexion réussie à la base de données !");
        } else {
            System.out.println("Échec de la connexion.");
        }
    }
}
