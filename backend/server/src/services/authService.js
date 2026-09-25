import jwt from "jsonwebtoken";

const SECRET_KEY = "mi_clave_secreta";

export const autenticarUsuario = (usuario, password) => {
    if (usuario !== "admin" || password !== "1234") {
        return null;
    }

    const token = jwt.sign(
        { usuario },
        SECRET_KEY,
        { expiresIn: "1h" }
    );

    return token;
};
