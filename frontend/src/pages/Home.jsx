import React from 'react';
import { useNavigate } from 'react-router-dom';
import './Home.css';

const sections = [
    { name: 'Pagos', icon: '💰' },
    { name: 'Barberos', icon: '✂️' },
    { name: 'Servicios', icon: '🧴' },
    { name: 'Agenda', icon: '📅' }
];

const Home = () => {
    const navigate = useNavigate();

    const handleLogout = () => {
        localStorage.removeItem('authToken');
        navigate('/');
    };

    const handleSectionClick = (section) => {
        alert(`Sección: ${section.name} (placeholder)`);
        // Aquí podés agregar navegación real si querés expandir cada sección
    };

    return (
        <div className="home-container">
            <div className="background"></div>
            <div className="home-content-wrapper">

                {/* Cabecera */}
                <header className="home-header">
                    <div className="logo-container">
                        <img src="/assets/logo.png" alt="Logo Clase V" className="logo-image" />
                    </div>
                    <button className="logout-button" onClick={handleLogout}>
                        Cerrar Sesión 🚪
                    </button>
                </header>

                {/* Contenido principal */}
                <main className="main-content">
                    <h1 className="welcome-title">¡Bienvenido!</h1>

                    <div className="dashboard-cards">
                        {sections.map((sec) => (
                            <div key={sec.name} className="dashboard-card" onClick={() => handleSectionClick(sec)}>
                                <div className="card-icon">{sec.icon}</div>
                                <div className="card-name">{sec.name}</div>
                            </div>
                        ))}
                    </div>
                </main>
            </div>
        </div>
    );
};

export default Home;
