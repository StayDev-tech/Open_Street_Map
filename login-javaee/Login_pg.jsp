<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
<head>
    <title>UniMap — Connexion</title>
    <link rel="stylesheet" type="text/css" href="Style.css">
</head>
<body>

<div class="topbar">
    <span class="logo">Uni<span>Map</span></span>
</div>

<div class="page">
    <div class="container">

        <div class="tabs">
            <a href="Login_pg.jsp" class="tab active">Connexion</a>
            <a href="Inscription.jsp" class="tab">Inscription</a>
        </div>

        <h2>Bon retour !</h2>
        <p class="subtitle">Connecte-toi pour accéder à la carte</p>

        <% if(request.getParameter("erreur") != null) { %>
            <div class="error-message">Identifiants incorrects, réessaie.</div>
        <% } %>

        <form action="Logservelet" method="post">
            <div class="form-group">
                <label for="username">Nom d'utilisateur</label>
                <input type="text" id="username" name="username" placeholder="Ton pseudo" required>
            </div>
            <div class="form-group">
                <label for="password">Mot de passe</label>
                <input type="password" id="password" name="password" placeholder="••••••••" required>
            </div>
            <button type="submit">Se connecter</button>
        </form>

        <p class="footer-link">Pas encore de compte ? <a href="Inscription.jsp">S'inscrire</a></p>
    </div>
</div>

</body>
</html>