package gestion;

import java.io.IOException;
import java.io.InputStream;
import java.io.UncheckedIOException;
import java.util.Properties;

/**
 * Lit les réglages dans config.properties (à côté des packages, dans src/main/java).
 * Ce fichier n'est pas envoyé sur GitHub : copier config.properties.example
 * et le remplir.
 */
public final class Config {

    private static final Properties PROPS = load();

    private Config() {
    }

    private static Properties load() {
        try (InputStream in = Config.class.getClassLoader().getResourceAsStream("config.properties")) {
            if (in == null) {
                throw new IllegalStateException(
                        "config.properties introuvable : copie config.properties.example dans src/main/java "
                        + "sous le nom config.properties et remplis-le.");
            }
            Properties props = new Properties();
            props.load(in);
            return props;
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }

    public static String get(String key) {
        String value = PROPS.getProperty(key);
        if (value == null) {
            throw new IllegalStateException("Réglage manquant dans config.properties : " + key);
        }
        return value.trim();
    }
}
