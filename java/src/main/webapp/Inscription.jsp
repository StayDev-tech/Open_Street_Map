<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
<head>
    <title>UniMap — Inscription</title>
    <link rel="stylesheet" type="text/css" href="Style.css">
    <link rel="icon" type="image/svg+xml" href="favicon.svg">
</head>
<body>

<div class="topbar">
    <span class="logo">Uni<span>Map</span></span>
</div>

<div class="page">
    <div class="container">

        <div class="tabs">
            <a href="Login_pg.jsp" class="tab">Connexion</a>
            <a href="Inscription.jsp" class="tab active">Inscription</a>
        </div>

        <h2>Créer un compte</h2>
        <p class="subtitle">C'est gratuit et rapide</p>

        <form action="InscriptionServlet" method="post">
            <div class="form-group">
                <label for="nom">Nom complet</label>
                <input type="text" id="nom" name="nom" placeholder="Ton nom" required>
            </div>
            <div class="form-group">
                <label for="username">Nom d'utilisateur</label>
                <input type="text" id="username" name="username" placeholder="Ton pseudo" required>
            </div>
            <div class="form-group">
                <label for="email">Email</label>
                <input type="email" id="email" name="email" placeholder="ton@email.com" required>
            </div>
            <div class="form-group">
                <label for="password">Mot de passe</label>
                <input type="password" id="password" name="password" placeholder="••••••••" required>
                <button type="button" class="btn-generate" onclick="genererMotDePasse()">
                    Générer un mot de passe sécurisé
                </button>
            </div>
            <button type="submit">Créer mon compte</button>
        </form>

        <p class="footer-link">Déjà un compte ? <a href="Login_pg.jsp">Se connecter</a></p>
    </div>
</div>

<script>
function genererMotDePasse() {
    const caracteres = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*";
    let mdp = "";
    for (let i = 0; i < 12; i++) {
        mdp += caracteres.charAt(Math.floor(Math.random() * caracteres.length));
    }
    document.getElementById("password").value = mdp;
    alert("Mot de passe généré : " + mdp + "\nNote-le bien !");
}
</script>

</body>
</html>