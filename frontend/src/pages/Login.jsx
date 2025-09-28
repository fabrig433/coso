import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import './Login.css'; 

// URL de tu API de Login en Django (vista personalizada con email)
const DJANGO_LOGIN_URL = 'http://localhost:8000/api/usuarios/login/';

function Login() {
    const navigate = useNavigate();

    const [formData, setFormData] = useState({
        email: '',
        password: '',
    });

    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value,
        });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError(null);
        setLoading(true);

        try {
            const response = await fetch(DJANGO_LOGIN_URL, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(formData),
            });

            const data = await response.json();

            if (response.ok) {
                const token = data.token;
                localStorage.setItem('authToken', token);
                console.log("Login exitoso, token guardado:", token);
                navigate('/home');
            } else {
                const errorMessage =
                    data.detail ||
                    data.email?.[0] ||
                    data.password?.[0] ||
                    "Credenciales inválidas. Intenta nuevamente.";
                throw new Error(errorMessage);
            }
        } catch (apiError) {
            console.error("Error al iniciar sesión:", apiError.message);
            setError(apiError.message || "Error de red o del servidor.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="login-container">
            <div className="login-background"></div>
            <div className="login-card">
                <div className="login-logo-container">
                    <img src="/assets/logo.png" alt="Logo Clase V" className="logo-image" />
                </div>

                <h2>Iniciar Sesión</h2>

                <form className="login-form" onSubmit={handleSubmit}>
                    <div className="input-group">
                        <span className="input-icon" role="img" aria-label="persona">👤</span>
                        <input
                            type="email"
                            placeholder="Correo Electrónico"
                            name="email"
                            autoComplete="email"
                            value={formData.email}
                            onChange={handleChange}
                            required
                        />
                    </div>

                    <div className="input-group">
                        <span className="input-icon" role="img" aria-label="candado">🔒</span>
                        <input
                            type="password"
                            placeholder="Contraseña"
                            name="password"
                            autoComplete="current-password"
                            value={formData.password}
                            onChange={handleChange}
                            required
                        />
                    </div>

                    <div className="form-options">
                        <label className="remember-me">
                            <input type="checkbox" /> Recordarme
                        </label>
                        <Link to="/forgot-password">¿Olvidaste la contraseña?</Link>
                    </div>

                    {error && <p style={{ color: 'red', fontSize: '0.9em' }}>{error}</p>}

                    <button type="submit" className="login-button" disabled={loading}>
                        {loading ? "Iniciando..." : "Entrar"}
                    </button>
                </form>

                <p className="register-link-container">
                    ¿No tienes una cuenta? <Link to="/register">Regístrate</Link>
                </p>
            </div>
        </div>
    );
}

export default Login;
