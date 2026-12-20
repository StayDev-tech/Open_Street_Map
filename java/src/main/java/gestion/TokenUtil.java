package gestion;

import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.security.GeneralSecurityException;
import java.util.HexFormat;

import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;

/**
 * Crée le lien de redirection vers Flask après une connexion réussie.
 * Le lien contient un jeton signé (HMAC-SHA256) avec le secret partagé :
 * Flask le vérifie dans app.py (token_is_valid), donc personne ne peut
 * se connecter en tapant simplement /auth?user=... dans le navigateur.
 */
public final class TokenUtil {

    /** Durée de validité du lien, en secondes (même valeur que TOKEN_MAX_AGE côté Python). */
    private static final long VALIDITY_SECONDS = 300;

    private TokenUtil() {
    }

    public static String flaskLoginUrl(String username) {
        long exp = System.currentTimeMillis() / 1000 + VALIDITY_SECONDS;
        String signature = sign(username + "|" + exp);
        return Config.get("flask.url") + "/auth"
                + "?user=" + URLEncoder.encode(username, StandardCharsets.UTF_8)
                + "&exp=" + exp
                + "&sig=" + signature;
    }

    private static String sign(String payload) {
        try {
            Mac mac = Mac.getInstance("HmacSHA256");
            byte[] key = Config.get("shared.secret").getBytes(StandardCharsets.UTF_8);
            mac.init(new SecretKeySpec(key, "HmacSHA256"));
            return HexFormat.of().formatHex(mac.doFinal(payload.getBytes(StandardCharsets.UTF_8)));
        } catch (GeneralSecurityException e) {
            throw new IllegalStateException(e);
        }
    }
}
