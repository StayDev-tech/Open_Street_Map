package gestion;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;

public class connexion {

    /** Ouvre une connexion à la base MySQL décrite dans config.properties. */
    public static Connection getConnection() throws SQLException {
        try {
            // Le "pilote" (driver) pour MySQL
            Class.forName("com.mysql.cj.jdbc.Driver");
        } catch (ClassNotFoundException e) {
            throw new SQLException("Pilote MySQL introuvable (mysql-connector-j dans WEB-INF/lib ?)", e);
        }
        return DriverManager.getConnection(
                Config.get("db.url"),
                Config.get("db.user"),
                Config.get("db.password"));
    }

    // Le main sert juste à TESTER si la connexion marche
    public static void main(String[] args) {
        try (Connection con = getConnection()) {
            System.out.println("Connexion réussie à la base de données !");
        } catch (Exception e) {
            System.out.println("Échec de la connexion : " + e.getMessage());
        }
    }
}
