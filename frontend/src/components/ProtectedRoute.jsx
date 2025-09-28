// frontend/src/components/ProtectedRoute.jsx

import React from 'react';
import { Navigate } from 'react-router-dom';

const ProtectedRoute = ({ children }) => {
    // 1. Verificar si existe el token de autenticación en el localStorage
    const isAuthenticated = localStorage.getItem('authToken');

    if (!isAuthenticated) {
        // 2. Si NO hay token, redirige a la página de Login (ruta raíz)
        return <Navigate to="/" replace />;
    }

    // 3. Si SÍ hay token, muestra el componente hijo (Home.jsx)
    return children;
};

export default ProtectedRoute;