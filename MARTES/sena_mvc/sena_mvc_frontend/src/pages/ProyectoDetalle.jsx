import { useState, useEffect } from "react";
import { useParams } from "react-router-dom";
import { getProyecto, asignarUsuario, quitarUsuario } from "../api/projects";
import { getUers } from "../api/users";

export default function ProyectoDetalle() {
  const { id }                     = useParams();
  const [proyecto,    setProyecto] = useState(null);
  const [todosUsr,    setTodosUsr] = useState([]);
  const [seleccionado, setSel]     = useState("");
  const [error,       setError]    = useState("");
  const [mensaje,     setMensaje]  = useState("");

  const token   = localStorage.getItem("token");
  const payload = token ? JSON.parse(atob(token.split(".")[1])) : {};
  const esAdmin = payload.rol === "admin";

  // ... resto igual

  const CULTIVOS_DISPONIBLES = [
  "Maíz", "Café", "Plátano", "Yuca", "Papa",
  "Frijol", "Aguacate", "Cacao", "Arroz", "Tomate"
  ];

  useEffect(() => { cargarDatos(); }, [id]);

  const cargarDatos = async () => {
    try {
      const resProyecto = await getProyecto(id);
      setProyecto(resProyecto.data);

      if (esAdmin) {
        const resUsuarios = await getUers();
        setTodosUsr(resUsuarios.data);
      }
    } catch { setError("Error al cargar datos."); }
  };

  const handleAsignar = async () => {
    if (!seleccionado) return;
    try {
      const res = await asignarUsuario(id, seleccionado);
      setProyecto(prev => ({
        ...prev,
        empleados: [...prev.empleados, res.data]
      }));
      setSel("");
      setMensaje("✅ Cultivo agregado correctamente.");
      setError("");
    } catch { setError("Error al asignar usuario."); }
  };

  const handleQuitar = async (usuarioId) => {
    try {
      await quitarUsuario(id, usuarioId);
      setProyecto(prev => ({
        ...prev,
        empleados: prev.empleados.filter(e => e.id !== usuarioId)
      }));
      setMensaje("✅ Usuario desasignado correctamente.");
      setError("");
    } catch { setError("Error al quitar usuario."); }
  };

  if (!proyecto) return <p className="p-4">Cargando...</p>;

  const asignados   = proyecto.empleados;
  const disponibles = todosUsr.filter(
    u => !asignados.some(e => e.id === u.id)
  );

  return (
    <div className="container-fluid py-3">
      <h2>{proyecto.nombre}</h2>
      <p className="text-muted">{proyecto.descripcion}</p>

      <h5 className="mt-4">Cultivos sembrados</h5>
      {asignados.length === 0 && (
        <p className="text-muted">Sin cultivos sembrados.</p>
      )}
      <div className="d-flex flex-wrap gap-2">
        {asignados.map((e, index) => (
          <span key={e.id} className="badge bg-primary d-flex align-items-center gap-1 fs-6">
            {CULTIVOS_DISPONIBLES[index % CULTIVOS_DISPONIBLES.length]}
            {esAdmin && (
              <button
                className="btn-close btn-close-white"
                style={{ fontSize: "0.6rem" }}
                title={`Quitar a ${e.nombre}`}
                onClick={() => handleQuitar(e.id)}
              />
            )}
          </span>
        ))}
      </div>

      {esAdmin && (
        <div className="mt-4">
          <h5>Agregar cultivo a la parcela</h5>
          {disponibles.length === 0 ? (
            <p className="text-muted">Todos los cultivos ya están agregados.</p>
          ) : (
            <div className="d-flex gap-2">
              <select className="form-select w-auto"
                value={seleccionado}
                onChange={e => setSel(e.target.value)}>
                <option value="">-- Seleccionar cultivo --</option>
                {disponibles.map((u, index) => (
                  <option key={u.id} value={u.id}>
                    {CULTIVOS_DISPONIBLES[index % CULTIVOS_DISPONIBLES.length]}
                  </option>
                ))}
              </select>
              <button className="btn btn-success"
                onClick={handleAsignar}>Agregar</button>
            </div>
          )}
        </div>
      )}

      {mensaje && <div className="alert alert-success mt-3">{mensaje}</div>}
      {error   && <div className="alert alert-danger  mt-3">{error}</div>}
    </div>
  );
}