import { autenticarUsuario } from "../services/authService.js";

export const login = (req, res) => {
    const { usuario, password } = req.body;

    const token = autenticarUsuario(usuario, password);

    if (!token) {
        return res.status(401).json({
            mensaje: "Usuario o contraseña incorrectos"
        });
    }

    res.json({
        mensaje: "Login exitoso",
        token
    });
};
