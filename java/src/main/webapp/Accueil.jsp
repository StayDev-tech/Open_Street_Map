<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>UniMap — Trouvez votre université</title>
    <link rel="icon" type="image/svg+xml" href="favicon.svg">
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet">
    <style>
        *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

        :root {
            --green:       #0F6E56;
            --green-mid:   #1D9E75;
            --green-light: #9FE1CB;
            --green-pale:  #E1F5EE;
            --dark:        #0A1F18;
            --white:       #FFFFFF;
        }

        html { scroll-behavior: smooth; }

        body {
            font-family: 'DM Sans', sans-serif;
            background: var(--dark);
            color: var(--white);
            overflow-x: hidden;
        }

        /* NAVBAR */
        nav {
            position: fixed;
            top: 0; left: 0; right: 0;
            z-index: 100;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 20px 48px;
            background: rgba(10, 31, 24, 0.85);
            backdrop-filter: blur(12px);
            border-bottom: 1px solid rgba(159, 225, 203, 0.08);
        }

        .nav-logo {
            font-family: 'Playfair Display', serif;
            font-size: 24px;
            font-weight: 900;
            color: var(--white);
        }

        .nav-logo em {
            color: var(--green-light);
            font-style: normal;
        }

        .nav-links {
            display: flex;
            gap: 32px;
            align-items: center;
        }

        .nav-links a {
            color: rgba(255,255,255,0.6);
            text-decoration: none;
            font-size: 14px;
            transition: color 0.2s;
        }

        .nav-links a:hover { color: var(--white); }

        .nav-cta {
            background: var(--green-mid) !important;
            color: var(--white) !important;
            padding: 9px 22px;
            border-radius: 100px;
            font-weight: 500 !important;
        }

        .nav-cta:hover { background: var(--green) !important; }

        /* HERO */
        .hero {
            min-height: 100vh;
            display: flex;
            align-items: center;
            position: relative;
            padding: 120px 48px 80px;
            overflow: hidden;
        }

        .orb {
            position: absolute;
            border-radius: 50%;
            filter: blur(80px);
            animation: float 8s ease-in-out infinite;
            pointer-events: none;
        }

        .orb-1 {
            width: 500px; height: 500px;
            background: radial-gradient(circle, rgba(29,158,117,0.25), transparent 70%);
            top: -100px; right: -100px;
        }

        .orb-2 {
            width: 350px; height: 350px;
            background: radial-gradient(circle, rgba(15,110,86,0.3), transparent 70%);
            bottom: 50px; left: -80px;
            animation-delay: -3s;
        }

        .orb-3 {
            width: 200px; height: 200px;
            background: radial-gradient(circle, rgba(159,225,203,0.15), transparent 70%);
            top: 40%; right: 30%;
            animation-delay: -5s;
        }

        @keyframes float {
            0%, 100% { transform: translateY(0px) scale(1); }
            50%       { transform: translateY(-30px) scale(1.05); }
        }

        .dots-grid {
            position: absolute;
            top: 0; right: 0;
            width: 50%; height: 100%;
            background-image: radial-gradient(rgba(159,225,203,0.12) 1px, transparent 1px);
            background-size: 32px 32px;
            mask-image: radial-gradient(ellipse 80% 80% at 80% 50%, black, transparent);
            pointer-events: none;
        }

        .hero-content {
            position: relative;
            z-index: 2;
            max-width: 680px;
        }

        .hero-badge {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(29,158,117,0.15);
            border: 1px solid rgba(29,158,117,0.3);
            padding: 6px 16px;
            border-radius: 100px;
            font-size: 13px;
            color: var(--green-light);
            margin-bottom: 28px;
            animation: fadeUp 0.6s ease both;
        }

        .badge-dot {
            width: 6px; height: 6px;
            background: var(--green-mid);
            border-radius: 50%;
            animation: pulse 2s ease-in-out infinite;
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; transform: scale(1); }
            50%       { opacity: 0.5; transform: scale(0.8); }
        }

        .hero-title {
            font-family: 'Playfair Display', serif;
            font-size: clamp(42px, 6vw, 76px);
            font-weight: 900;
            line-height: 1.05;
            letter-spacing: -2px;
            margin-bottom: 24px;
            animation: fadeUp 0.6s ease 0.1s both;
        }

        .hero-title .accent {
            color: var(--green-light);
            font-style: italic;
        }

        .hero-subtitle {
            font-size: 18px;
            font-weight: 300;
            color: rgba(255,255,255,0.6);
            line-height: 1.7;
            max-width: 520px;
            margin-bottom: 44px;
            animation: fadeUp 0.6s ease 0.2s both;
        }

        .hero-actions {
            display: flex;
            gap: 16px;
            align-items: center;
            animation: fadeUp 0.6s ease 0.3s both;
        }

        .btn-primary {
            background: var(--green-mid);
            color: var(--white);
            padding: 14px 32px;
            border-radius: 100px;
            font-size: 15px;
            font-weight: 500;
            text-decoration: none;
            transition: background 0.2s, transform 0.15s;
            display: inline-block;
        }

        .btn-primary:hover {
            background: var(--green);
            transform: translateY(-2px);
        }

        .btn-ghost {
            color: rgba(255,255,255,0.7);
            font-size: 15px;
            text-decoration: none;
            display: inline-flex;
            align-items: center;
            gap: 8px;
            transition: color 0.2s;
        }

        .btn-ghost:hover { color: var(--white); }

        .btn-ghost::after {
            content: '→';
            transition: transform 0.2s;
        }

        .btn-ghost:hover::after { transform: translateX(4px); }

        .hero-stats {
            display: flex;
            gap: 40px;
            margin-top: 60px;
            animation: fadeUp 0.6s ease 0.4s both;
        }

        .stat-num {
            font-family: 'Playfair Display', serif;
            font-size: 36px;
            font-weight: 700;
            color: var(--green-light);
        }

        .stat-label {
            font-size: 13px;
            color: rgba(255,255,255,0.45);
            margin-top: 2px;
        }

        /* CARTE FLOTTANTE */
        .hero-visual {
            position: absolute;
            right: 48px;
            top: 50%;
            transform: translateY(-50%);
            width: 420px;
            animation: fadeUp 0.8s ease 0.5s both;
            z-index: 2;
        }

        .map-card {
            background: rgba(255,255,255,0.04);
            border: 1px solid rgba(159,225,203,0.12);
            border-radius: 20px;
            padding: 24px;
            backdrop-filter: blur(8px);
        }

        .map-card-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 16px;
        }

        .map-card-title { font-size: 13px; color: rgba(255,255,255,0.5); }

        .map-card-badge {
            background: rgba(29,158,117,0.2);
            color: var(--green-light);
            font-size: 11px;
            padding: 3px 10px;
            border-radius: 100px;
        }

        .fake-map {
            width: 100%;
            height: 200px;
            background: rgba(15,110,86,0.08);
            border-radius: 12px;
            position: relative;
            overflow: hidden;
            border: 1px solid rgba(159,225,203,0.08);
        }

        .map-line {
            position: absolute;
            background: rgba(159,225,203,0.15);
            border-radius: 4px;
        }

        .map-dot {
            position: absolute;
            width: 10px; height: 10px;
            background: var(--green-mid);
            border-radius: 50%;
            border: 2px solid var(--white);
            animation: mapPulse 2.5s ease-in-out infinite;
        }

        .map-dot::after {
            content: '';
            position: absolute;
            top: -4px; left: -4px;
            width: 18px; height: 18px;
            background: rgba(29,158,117,0.3);
            border-radius: 50%;
            animation: mapRipple 2.5s ease-in-out infinite;
        }

        @keyframes mapPulse {
            0%, 100% { transform: scale(1); }
            50%       { transform: scale(1.2); }
        }

        @keyframes mapRipple {
            0%   { transform: scale(1); opacity: 0.6; }
            100% { transform: scale(2.5); opacity: 0; }
        }

        .map-dot:nth-child(2) { animation-delay: -0.8s; }
        .map-dot:nth-child(2)::after { animation-delay: -0.8s; }
        .map-dot:nth-child(3) { animation-delay: -1.6s; }
        .map-dot:nth-child(3)::after { animation-delay: -1.6s; }

        .uni-list-preview {
            margin-top: 16px;
            display: flex;
            flex-direction: column;
            gap: 10px;
        }

        .uni-row {
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 10px 14px;
            background: rgba(255,255,255,0.03);
            border-radius: 10px;
            border: 1px solid rgba(255,255,255,0.05);
            animation: slideIn 0.5s ease both;
        }

        .uni-row:nth-child(1) { animation-delay: 0.8s; }
        .uni-row:nth-child(2) { animation-delay: 1s; }
        .uni-row:nth-child(3) { animation-delay: 1.2s; }

        @keyframes slideIn {
            from { opacity: 0; transform: translateX(20px); }
            to   { opacity: 1; transform: translateX(0); }
        }

        .uni-dot {
            width: 8px; height: 8px;
            background: var(--green-mid);
            border-radius: 50%;
            flex-shrink: 0;
        }

        .uni-info { flex: 1; }

        .uni-name-preview {
            font-size: 12px;
            font-weight: 500;
            color: rgba(255,255,255,0.8);
        }

        .uni-country {
            font-size: 11px;
            color: rgba(255,255,255,0.35);
            margin-top: 1px;
        }

        .uni-tag {
            font-size: 10px;
            background: rgba(29,158,117,0.15);
            color: var(--green-light);
            padding: 2px 8px;
            border-radius: 100px;
        }

        /* FEATURES */
        .features {
            padding: 100px 48px;
            background: #0D1F18;
        }

        .section-label {
            font-size: 12px;
            font-weight: 500;
            color: var(--green-light);
            letter-spacing: 0.15em;
            text-transform: uppercase;
            margin-bottom: 16px;
        }

        .section-title {
            font-family: 'Playfair Display', serif;
            font-size: clamp(28px, 4vw, 44px);
            font-weight: 700;
            line-height: 1.15;
            letter-spacing: -1px;
            max-width: 500px;
            margin-bottom: 60px;
        }

        .features-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 24px;
        }

        .feature-card {
            background: rgba(255,255,255,0.03);
            border: 1px solid rgba(159,225,203,0.08);
            border-radius: 16px;
            padding: 28px;
            transition: background 0.2s, border-color 0.2s, transform 0.2s;
        }

        .feature-card:hover {
            background: rgba(29,158,117,0.08);
            border-color: rgba(29,158,117,0.25);
            transform: translateY(-4px);
        }

        .feature-icon {
            width: 44px; height: 44px;
            background: rgba(29,158,117,0.15);
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 20px;
            margin-bottom: 16px;
        }

        .feature-title {
            font-size: 16px;
            font-weight: 500;
            margin-bottom: 8px;
        }

        .feature-desc {
            font-size: 13px;
            color: rgba(255,255,255,0.45);
            line-height: 1.6;
        }

        /* CTA */
        .cta-section {
            padding: 100px 48px;
            text-align: center;
            position: relative;
            overflow: hidden;
        }

        .cta-section::before {
            content: '';
            position: absolute;
            top: 50%; left: 50%;
            transform: translate(-50%, -50%);
            width: 600px; height: 300px;
            background: radial-gradient(ellipse, rgba(29,158,117,0.15), transparent 70%);
            pointer-events: none;
        }

        .cta-title {
            font-family: 'Playfair Display', serif;
            font-size: clamp(30px, 4vw, 48px);
            font-weight: 700;
            letter-spacing: -1px;
            margin-bottom: 16px;
        }

        .cta-sub {
            font-size: 16px;
            color: rgba(255,255,255,0.5);
            margin-bottom: 36px;
        }

        .cta-buttons {
            display: flex;
            gap: 16px;
            justify-content: center;
            align-items: center;
        }
        
        .feature-icon svg {
		    width: 22px;
		    height: 22px;
		    stroke: #1D9E75;
		    stroke-width: 1.8;
		}

        /* FOOTER */
        footer {
            padding: 28px 48px;
            border-top: 1px solid rgba(255,255,255,0.06);
            display: flex;
            align-items: center;
            justify-content: space-between;
        }

        .footer-logo {
            font-family: 'Playfair Display', serif;
            font-size: 18px;
            font-weight: 700;
        }

        .footer-logo em {
            color: var(--green-light);
            font-style: normal;
        }

        .footer-copy {
            font-size: 13px;
            color: rgba(255,255,255,0.3);
        }

        @keyframes fadeUp {
            from { opacity: 0; transform: translateY(24px); }
            to   { opacity: 1; transform: translateY(0); }
        }

        @media (max-width: 900px) {
            .hero-visual { display: none; }
            .features-grid { grid-template-columns: 1fr; }
            nav { padding: 16px 24px; }
            .hero { padding: 100px 24px 60px; }
            .features, .cta-section { padding: 60px 24px; }
        }
    </style>
    <script src="https://unpkg.com/lucide@latest"></script>
</head>
<body>

<nav>
    <div class="nav-logo">Uni<em>Map</em></div>
    <div class="nav-links">
        <a href="#fonctionnalites">Fonctionnalités</a>
        <a href="#apropos">À propos</a>
        <a href="Login_pg.jsp">Se connecter</a>
        <a href="Inscription.jsp" class="nav-cta">Commencer</a>
    </div>
</nav>

<section class="hero">
    <div class="orb orb-1"></div>
    <div class="orb orb-2"></div>
    <div class="orb orb-3"></div>
    <div class="dots-grid"></div>

    <div class="hero-content">
        <div class="hero-badge">
            <span class="badge-dot"></span>
            Plateforme gratuite pour étudiants
        </div>

        <h1 class="hero-title">
            Trouvez votre<br>
            université en<br>
            <span class="accent">Afrique.</span>
        </h1>

        <p class="hero-subtitle">
            UniMap centralise les universités d'Afrique Centrale et du Nord sur une carte interactive. Filières, langues, frais de scolarité — tout en un clic.
        </p>

        <div class="hero-actions">
            <a href="Inscription.jsp" class="btn-primary">Créer un compte gratuit</a>
            <a href="Login_pg.jsp" class="btn-ghost">Se connecter</a>
        </div>

        <div class="hero-stats">
            <div class="stat-item">
                <div class="stat-num">30+</div>
                <div class="stat-label">Universités indexées</div>
            </div>
            <div class="stat-item">
                <div class="stat-num">8</div>
                <div class="stat-label">Pays couverts</div>
            </div>
            <div class="stat-item">
                <div class="stat-num">100%</div>
                <div class="stat-label">Gratuit</div>
            </div>
        </div>
    </div>

    <div class="hero-visual">
        <div class="map-card">
            <div class="map-card-header">
                <span class="map-card-title">Carte interactive</span>
                <span class="map-card-badge">En direct</span>
            </div>
            <div class="fake-map">
                <div class="map-line" style="width:80%;height:1px;top:40%;left:10%;"></div>
                <div class="map-line" style="width:1px;height:60%;top:20%;left:35%;"></div>
                <div class="map-line" style="width:50%;height:1px;top:65%;left:25%;"></div>
                <div class="map-line" style="width:1px;height:40%;top:30%;left:65%;"></div>
                <div class="map-dot" style="top:35%;left:30%;"></div>
                <div class="map-dot" style="top:55%;left:60%;"></div>
                <div class="map-dot" style="top:25%;left:55%;"></div>
            </div>
            <div class="uni-list-preview">
                <div class="uni-row">
                    <div class="uni-dot"></div>
                    <div class="uni-info">
                        <div class="uni-name-preview">University of Yaoundé I</div>
                        <div class="uni-country">Yaoundé, Cameroun</div>
                    </div>
                    <span class="uni-tag">Sciences</span>
                </div>
                <div class="uni-row">
                    <div class="uni-dot"></div>
                    <div class="uni-info">
                        <div class="uni-name-preview">Université Omar Bongo</div>
                        <div class="uni-country">Libreville, Gabon</div>
                    </div>
                    <span class="uni-tag">Droit</span>
                </div>
                <div class="uni-row">
                    <div class="uni-dot"></div>
                    <div class="uni-info">
                        <div class="uni-name-preview">Université d'Alger 1</div>
                        <div class="uni-country">Alger, Algérie</div>
                    </div>
                    <span class="uni-tag">Médecine</span>
                </div>
            </div>
        </div>
    </div>
</section>

<section class="features" id="fonctionnalites">
    <div class="section-label">Fonctionnalités</div>
    <h2 class="section-title">Tout ce dont tu as besoin pour choisir</h2>
  	<div class="features-grid">
	    <div class="feature-card">
	        <div class="feature-icon"><i data-lucide="map"></i></div>
	        <div class="feature-title">Carte interactive</div>
	        <div class="feature-desc">Visualise toutes les universités sur une carte OpenStreetMap. Un clic suffit pour voir les détails.</div>
    	</div>
    	<div class="feature-card">
	        <div class="feature-icon"><i data-lucide="search"></i></div>
	        <div class="feature-title">Recherche par pays</div>
	        <div class="feature-desc">Filtre par pays, ville ou nom. Les résultats se mettent à jour instantanément.</div>
    	</div>
    	<div class="feature-card">
	        <div class="feature-icon"><i data-lucide="file-text"></i></div>
	        <div class="feature-title">Fiches complètes</div>
	        <div class="feature-desc">Filières, langues, frais de scolarité, classement et site web officiel.</div>
	    </div>
	    <div class="feature-card">
	        <div class="feature-icon"><i data-lucide="bookmark"></i></div>
	        <div class="feature-title">Mes favoris</div>
	        <div class="feature-desc">Sauvegarde les universités qui t'intéressent et retrouve-les depuis ton compte.</div>
	    </div>
	    <div class="feature-card">
	        <div class="feature-icon"><i data-lucide="map-pin"></i></div>
	        <div class="feature-title">Géolocalisation précise</div>
	        <div class="feature-desc">Coordonnées GPS récupérées automatiquement via l'API OpenStreetMap Nominatim.</div>
	    </div>
	    <div class="feature-card">
	        <div class="feature-icon"><i data-lucide="shield-check"></i></div>
	        <div class="feature-title">Compte sécurisé</div>
	        <div class="feature-desc">Inscription gratuite et rapide. Tes données sont protégées.</div>
	    </div>
	</div>
</section>

<section class="cta-section" id="apropos">
    <h2 class="cta-title">Prêt à explorer ?</h2>
    <p class="cta-sub">Crée ton compte en 30 secondes et accède à la carte.</p>
    <div class="cta-buttons">
        <a href="Inscription.jsp" class="btn-primary">Créer un compte gratuit</a>
        <a href="Login_pg.jsp" class="btn-ghost">J'ai déjà un compte</a>
    </div>
</section>

<footer>
    <div class="footer-logo">Uni<em>Map</em></div>
    <div class="footer-copy">Projet étudiant — Stacey Kemgo & Nancy Ahanda· 2026</div>
</footer>
<script>lucide.createIcons();</script>
</body>
</html>