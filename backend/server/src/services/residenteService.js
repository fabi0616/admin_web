const residentes = [
    {
        id: 1,
        nombre: "Juan Perez"
    },
    {
        id: 2,
        nombre: "Maria Gomez"
    }
];

export const obtenerResidentes = () => {
    return residentes;
};

export const agregarResidente = (residente) => {
    residentes.push(residente);
    return residente;
};

export const actualizarResidente = (id, nombre) => {
    const residente = residentes.find(r => r.id == id);

    if (residente) {
        residente.nombre = nombre;
        return residente;
    }

    return null;
};

export const eliminarResidente = (id) => {
    const indice = residentes.findIndex(r => r.id == id);

    if (indice !== -1) {
        return residentes.splice(indice, 1);
    }

    return null;
};