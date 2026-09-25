import {
    obtenerResidentes,
    agregarResidente,
    actualizarResidente,
    eliminarResidente
} from "../services/residenteService.js";

export const listarResidentes = (req, res) => {
    res.status(200).json(obtenerResidentes());
};

export const crearResidente = (req, res) => {
    const nuevo = agregarResidente(req.body);
    res.status(201).json(nuevo);
};

export const editarResidente = (req, res) => {
    const residente = actualizarResidente(
        req.params.id,
        req.body.nombre
    );

    if (!residente) {
        return res.status(404).json({
            mensaje: "Residente no encontrado"
        });
    }

    res.json(residente);
};

export const borrarResidente = (req, res) => {
    const eliminado = eliminarResidente(req.params.id);

    if (!eliminado) {
        return res.status(404).json({
            mensaje: "Residente no encontrado"
        });
    }

    res.json({
        mensaje: "Residente eliminado"
    });
};