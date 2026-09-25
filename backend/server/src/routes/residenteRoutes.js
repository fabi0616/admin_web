import express from "express";

import {
    listarResidentes,
    crearResidente,
    editarResidente,
    borrarResidente
} from "../controllers/residenteController.js";

import { verificarToken } from "../middleware/authMiddleware.js";

const router = express.Router();

router.get("/residentes", verificarToken, listarResidentes);
router.post("/residentes", verificarToken, crearResidente);
router.put("/residentes/:id", verificarToken, editarResidente);
router.delete("/residentes/:id", verificarToken, borrarResidente);

export default router;
