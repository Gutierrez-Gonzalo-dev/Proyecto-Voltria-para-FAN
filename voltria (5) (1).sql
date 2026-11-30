-- phpMyAdmin SQL Dump
-- version 5.2.3
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 30-11-2026 a las 04:44:13
-- Versión del servidor: 10.11.16-MariaDB
-- Versión de PHP: 8.5.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `voltria`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `actividad`
--

CREATE TABLE `actividad` (
  `id_actividad` int(11) NOT NULL,
  `id_zona` int(11) NOT NULL,
  `id_alerta` int(11) DEFAULT NULL,
  `nombre` varchar(120) NOT NULL,
  `fecha_actividad` datetime NOT NULL,
  `lugar` varchar(150) NOT NULL,
  `cupo` int(11) NOT NULL,
  `estado` enum('Próximamente','Inscripciones abiertas','En curso','Finalizada','Cancelada') NOT NULL DEFAULT 'Próximamente',
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `latitud` decimal(10,8) DEFAULT NULL,
  `longitud` decimal(11,8) DEFAULT NULL
) ;

--
-- Volcado de datos para la tabla `actividad`
--

INSERT INTO `actividad` (`id_actividad`, `id_zona`, `id_alerta`, `nombre`, `fecha_actividad`, `lugar`, `cupo`, `estado`, `fecha_creacion`, `fecha_actualizacion`, `latitud`, `longitud`) VALUES
(1, 1, 1, 'Orientación al voluntariado', '2026-11-16 08:10:02', 'Sala 1', 13, 'Finalizada', '2026-11-15 23:00:00', '2026-11-30 01:54:00', -16.37610000, -60.96280000),
(2, 2, 2, 'Comunicación de alertas', '2026-11-28 08:10:02', 'Sala 2', 14, 'Inscripciones abiertas', '2026-11-15 23:00:00', '2026-11-30 01:54:00', -16.37420000, -60.96060000),
(3, 3, NULL, 'Lectura del mapa comunitario', '2026-11-18 08:10:02', 'Sala 3', 15, 'Finalizada', '2026-11-15 23:00:00', '2026-11-30 01:54:00', -16.37230000, -60.95840000),
(4, 4, 4, 'Prevención en el bosque', '2026-11-29 08:10:02', 'Sala 4', 16, 'Próximamente', '2026-11-15 23:00:00', '2026-11-30 01:54:00', -16.37040000, -60.95620000),
(5, 5, 5, 'Cuidado de áreas verdes', '2026-11-26 08:10:02', 'Sala  5', 17, 'En curso', '2026-11-15 23:00:00', '2026-11-30 01:54:00', -16.36850000, -60.96500000),
(6, 6, NULL, 'Organización del voluntariado', '2026-11-17 08:10:02', 'Sala 6', 18, 'Finalizada', '2026-11-15 23:00:00', '2026-11-30 01:54:00', -16.36660000, -60.96280000),
(7, 7, 7, 'Registro de observaciones', '2026-11-30 08:10:02', 'Sala 7', 19, 'Inscripciones abiertas', '2026-11-15 23:00:00', '2026-11-30 01:54:00', -16.37800000, -60.96060000),
(8, 8, 8, 'Preparación comunitaria', '2026-11-30 08:10:02', 'Sala 8', 20, 'Próximamente', '2026-11-15 23:00:00', '2026-11-30 01:54:00', -16.37610000, -60.95840000),
(9, 9, NULL, 'Educación climática', '2026-11-20 08:10:02', 'Sala 9', 21, 'Finalizada', '2026-11-15 23:00:00', '2026-11-30 01:54:00', -16.37420000, -60.95620000),
(10, 10, 10, 'Participación por zonas', '2026-11-28 08:10:02', 'Sala 10', 22, 'Cancelada', '2026-11-15 23:00:00', '2026-11-30 01:54:00', -16.37230000, -60.96500000),
(105, 1, NULL, 'Cartografía comunitaria', '2025-05-15 09:00:00', 'Aula comunitaria', 10, 'Finalizada', '2025-05-15 04:00:00', '2026-11-30 01:54:00', -16.37800000, -60.96500000),
(106, 2, NULL, 'Lectura de alertas', '2025-06-15 09:00:00', 'Aula comunitaria', 10, 'Finalizada', '2025-06-15 04:00:00', '2026-11-30 01:54:00', -16.37610000, -60.96280000),
(107, 3, NULL, 'Educación climática', '2025-07-15 09:00:00', 'Aula comunitaria', 10, 'Finalizada', '2025-07-15 04:00:00', '2026-11-30 01:54:00', -16.37420000, -60.96060000),
(108, 1, NULL, 'Prevención comunitaria', '2025-08-15 09:00:00', 'Aula comunitaria', 10, 'Finalizada', '2025-08-15 04:00:00', '2026-11-30 01:54:00', -16.37230000, -60.95840000),
(109, 2, NULL, 'Cuidado del bosque', '2025-09-15 09:00:00', 'Aula comunitaria', 10, 'Finalizada', '2025-09-15 04:00:00', '2026-11-30 01:54:00', -16.37040000, -60.95620000),
(110, 3, NULL, 'Organización del voluntariado', '2025-10-15 09:00:00', 'Aula comunitaria', 10, 'Finalizada', '2025-10-15 04:00:00', '2026-11-30 01:54:00', -16.36850000, -60.96500000);

--
-- Disparadores `actividad`
--
DELIMITER $$
CREATE TRIGGER `trg_actividad_delete` AFTER DELETE ON `actividad` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'actividad', OLD.id_actividad, 'DELETE', CONCAT(
    'Eliminó capacitación #',
    OLD.id_actividad,
    ' · ',
    COALESCE(CAST(OLD.nombre AS CHAR), 'sin valor'),
    ' · estado: ',
    COALESCE(CAST(OLD.estado AS CHAR), 'sin valor'),
    ' · cupo: ',
    COALESCE(CAST(OLD.cupo AS CHAR), 'sin valor'), ' · coordenadas: ', COALESCE(CONCAT(OLD.latitud, ', ', OLD.longitud), 'sin registrar')))
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `trg_actividad_insert` AFTER INSERT ON `actividad` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'actividad', NEW.id_actividad, 'INSERT', CONCAT(
    'Creó capacitación #',
    NEW.id_actividad,
    ' · ',
    COALESCE(CAST(NEW.nombre AS CHAR), 'sin valor'),
    ' · estado: ',
    COALESCE(CAST(NEW.estado AS CHAR), 'sin valor'),
    ' · cupo: ',
    COALESCE(CAST(NEW.cupo AS CHAR), 'sin valor'), ' · coordenadas: ', COALESCE(CONCAT(NEW.latitud, ', ', NEW.longitud), 'sin registrar')))
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `trg_actividad_update` AFTER UPDATE ON `actividad` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'actividad', NEW.id_actividad, 'UPDATE', CONCAT(
    'Actualizó capacitación #',
    NEW.id_actividad,
    ' · ',
    COALESCE(CAST(NEW.nombre AS CHAR), 'sin valor'),
    IF(OLD.id_zona <=> NEW.id_zona, '', CONCAT(' · zona: ',COALESCE(CAST(OLD.id_zona AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.id_zona AS CHAR), 'sin valor'))),
    IF(OLD.id_alerta <=> NEW.id_alerta, '', CONCAT(' · alerta: ',COALESCE(CAST(OLD.id_alerta AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.id_alerta AS CHAR), 'sin valor'))),
    IF(OLD.fecha_actividad <=> NEW.fecha_actividad, '', CONCAT(' · fecha: ',COALESCE(CAST(OLD.fecha_actividad AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.fecha_actividad AS CHAR), 'sin valor'))),
    IF(OLD.lugar <=> NEW.lugar, '', CONCAT(' · lugar: ',COALESCE(CAST(OLD.lugar AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.lugar AS CHAR), 'sin valor'))),
    IF(OLD.cupo <=> NEW.cupo, '', CONCAT(' · cupo: ',COALESCE(CAST(OLD.cupo AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.cupo AS CHAR), 'sin valor'))),
    IF(OLD.estado <=> NEW.estado, '', CONCAT(' · estado: ',COALESCE(CAST(OLD.estado AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.estado AS CHAR), 'sin valor'))),
    IF(OLD.nombre <=> NEW.nombre, '', CONCAT(' · nombre: ',COALESCE(CAST(OLD.nombre AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.nombre AS CHAR), 'sin valor'))),
    IF(OLD.latitud <=> NEW.latitud AND OLD.longitud <=> NEW.longitud, '',
       CONCAT(' · punto de encuentro: ',COALESCE(CONCAT(OLD.latitud, ', ', OLD.longitud),'sin registrar'),
              ' → ',COALESCE(CONCAT(NEW.latitud, ', ', NEW.longitud),'sin registrar')))))
$$
DELIMITER ;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `alerta`
--

CREATE TABLE `alerta` (
  `id_alerta` int(11) NOT NULL,
  `id_zona` int(11) NOT NULL,
  `fecha_hora` timestamp NOT NULL DEFAULT current_timestamp(),
  `tipo` varchar(30) NOT NULL,
  `fuente` varchar(150) NOT NULL,
  `referencia` varchar(150) NOT NULL,
  `latitud` decimal(10,8) NOT NULL,
  `longitud` decimal(11,8) NOT NULL,
  `estado` enum('Activa','Inactiva','Pendiente','Verificada') NOT NULL DEFAULT 'Pendiente',
  `area_ha` decimal(12,4) DEFAULT NULL,
  `detalles` text DEFAULT NULL,
  `fecha_verificacion` datetime DEFAULT NULL,
  `activo` tinyint(4) NOT NULL DEFAULT 1,
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ;

--
-- Volcado de datos para la tabla `alerta`
--

INSERT INTO `alerta` (`id_alerta`, `id_zona`, `fecha_hora`, `tipo`, `fuente`, `referencia`, `latitud`, `longitud`, `estado`, `area_ha`, `detalles`, `fecha_verificacion`, `activo`, `fecha_creacion`, `fecha_actualizacion`) VALUES
(1, 1, '2026-11-06 16:00:00', 'Humo', 'Ejercicio comunitario', 'Registro de práctica 01', -16.35100000, -60.94900000, 'Verificada', 0.1000, 'Observación ficticia del sector 01.', '2026-11-06 09:00:00', 1, '2026-11-06 16:00:00', '2026-11-06 17:00:00'),
(2, 2, '2026-11-07 16:00:00', 'Quema reportada', 'Ejercicio comunitario', 'Registro de práctica 02', -16.35200000, -60.94800000, 'Pendiente', NULL, 'Observación ficticia del sector 02.', NULL, 1, '2026-11-07 16:00:00', '2026-11-07 16:00:00'),
(3, 3, '2026-11-08 16:00:00', 'Incendio reportado', 'Ejercicio comunitario', 'Registro de práctica 03', -16.35300000, -60.94700000, 'Verificada', 0.3000, 'Observación ficticia del sector 03.', '2026-11-08 09:00:00', 1, '2026-11-08 16:00:00', '2026-11-08 17:00:00'),
(4, 4, '2026-11-09 16:00:00', 'Humo', 'Ejercicio comunitario', 'Registro de práctica 04', -16.35400000, -60.94600000, 'Pendiente', NULL, 'Observación ficticia del sector 04.', NULL, 1, '2026-11-09 16:00:00', '2026-11-09 16:00:00'),
(5, 5, '2026-11-10 16:00:00', 'Quema reportada', 'Ejercicio comunitario', 'Registro de práctica 05', -16.35500000, -60.94500000, 'Verificada', 0.5000, 'Observación ficticia del sector 05.', '2026-11-10 09:00:00', 1, '2026-11-10 16:00:00', '2026-11-10 17:00:00'),
(6, 6, '2026-11-11 16:00:00', 'Incendio reportado', 'Ejercicio comunitario', 'Registro de práctica 06', -16.35600000, -60.94400000, 'Pendiente', NULL, 'Observación ficticia del sector 06.', NULL, 1, '2026-11-11 16:00:00', '2026-11-11 16:00:00'),
(7, 7, '2026-11-12 16:00:00', 'Humo', 'Ejercicio comunitario', 'Registro de práctica 07', -16.35700000, -60.94300000, 'Verificada', 0.7000, 'Observación ficticia del sector 07.', '2026-11-12 09:00:00', 1, '2026-11-12 16:00:00', '2026-11-12 17:00:00'),
(8, 8, '2026-11-13 16:00:00', 'Quema reportada', 'Ejercicio comunitario', 'Registro de práctica 08', -16.35800000, -60.94200000, 'Pendiente', NULL, 'Observación ficticia del sector 08.', NULL, 1, '2026-11-13 16:00:00', '2026-11-13 16:00:00'),
(9, 9, '2026-11-14 16:00:00', 'Incendio reportado', 'Ejercicio comunitario', 'Registro de práctica 09', -16.35900000, -60.94100000, 'Verificada', 0.9000, 'Observación ficticia del sector 09.', '2026-11-14 09:00:00', 1, '2026-11-14 16:00:00', '2026-11-14 17:00:00'),
(10, 10, '2026-11-15 16:00:00', 'Humo', 'Ejercicio comunitario', 'Registro de práctica 10', -16.36000000, -60.94000000, 'Pendiente', NULL, 'Observación ficticia del sector 10.', NULL, 1, '2026-11-15 16:00:00', '2026-11-15 16:00:00');

--
-- Disparadores `alerta`
--
DELIMITER $$
CREATE TRIGGER `trg_alerta_delete` AFTER DELETE ON `alerta` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'alerta', OLD.id_alerta, 'DELETE', CONCAT(
    'Eliminó alerta #',
    OLD.id_alerta,
    ' · ',
    COALESCE(CAST(OLD.tipo AS CHAR), 'sin valor'),
    ' · estado: ',
    COALESCE(CAST(OLD.estado AS CHAR), 'sin valor'),
    ' · habilitación: ',
    IF(OLD.activo=1,'Activo','Inactivo'), ' · coordenadas: ', COALESCE(CONCAT(OLD.latitud, ', ', OLD.longitud), 'sin registrar')))
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `trg_alerta_insert` AFTER INSERT ON `alerta` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'alerta', NEW.id_alerta, 'INSERT', CONCAT(
    'Creó alerta #',
    NEW.id_alerta,
    ' · ',
    COALESCE(CAST(NEW.tipo AS CHAR), 'sin valor'),
    ' · estado: ',
    COALESCE(CAST(NEW.estado AS CHAR), 'sin valor'),
    ' · habilitación: ',
    IF(NEW.activo=1,'Activo','Inactivo'), ' · coordenadas: ', COALESCE(CONCAT(NEW.latitud, ', ', NEW.longitud), 'sin registrar')))
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `trg_alerta_update` AFTER UPDATE ON `alerta` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'alerta', NEW.id_alerta, 'UPDATE', CONCAT(
    'Actualizó alerta #',
    NEW.id_alerta,
    ' · ',
    COALESCE(CAST(NEW.tipo AS CHAR), 'sin valor'),
    IF(OLD.id_zona <=> NEW.id_zona, '', CONCAT(' · zona: ',COALESCE(CAST(OLD.id_zona AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.id_zona AS CHAR), 'sin valor'))),
    IF(OLD.fecha_hora <=> NEW.fecha_hora, '', CONCAT(' · fecha hora: ',COALESCE(CAST(OLD.fecha_hora AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.fecha_hora AS CHAR), 'sin valor'))),
    IF(OLD.tipo <=> NEW.tipo, '', CONCAT(' · tipo: ',COALESCE(CAST(OLD.tipo AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.tipo AS CHAR), 'sin valor'))),
    IF(OLD.fuente <=> NEW.fuente, '', CONCAT(' · fuente: ',COALESCE(CAST(OLD.fuente AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.fuente AS CHAR), 'sin valor'))),
    IF(OLD.referencia <=> NEW.referencia, '', CONCAT(' · referencia: ',COALESCE(CAST(OLD.referencia AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.referencia AS CHAR), 'sin valor'))),
    IF(OLD.latitud <=> NEW.latitud, '', CONCAT(' · latitud: ',COALESCE(CAST(OLD.latitud AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.latitud AS CHAR), 'sin valor'))),
    IF(OLD.longitud <=> NEW.longitud, '', CONCAT(' · longitud: ',COALESCE(CAST(OLD.longitud AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.longitud AS CHAR), 'sin valor'))),
    IF(OLD.estado <=> NEW.estado, '', CONCAT(' · estado: ',COALESCE(CAST(OLD.estado AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.estado AS CHAR), 'sin valor'))),
    IF(OLD.area_ha <=> NEW.area_ha, '', CONCAT(' · hectáreas: ',COALESCE(CAST(OLD.area_ha AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.area_ha AS CHAR), 'sin valor'))),
    IF(OLD.detalles <=> NEW.detalles, '', ' · detalles actualizada/o'),
    IF(OLD.fecha_verificacion <=> NEW.fecha_verificacion, '', CONCAT(' · fecha verificacion: ',COALESCE(CAST(OLD.fecha_verificacion AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.fecha_verificacion AS CHAR), 'sin valor'))),
    IF(OLD.activo <=> NEW.activo, '', CONCAT(' · habilitación: ',IF(OLD.activo=1,'Activo','Inactivo'),' → ',IF(NEW.activo=1,'Activo','Inactivo')))))
$$
DELIMITER ;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `bitacora`
--

CREATE TABLE `bitacora` (
  `id_bitacora` int(11) NOT NULL,
  `id_usuario` int(11) DEFAULT NULL,
  `actor_nombre` varchar(200) DEFAULT NULL,
  `actor_rol` varchar(45) DEFAULT NULL,
  `origen` varchar(32) DEFAULT NULL,
  `tabla_afectada` varchar(45) NOT NULL,
  `id_registro` int(11) DEFAULT NULL,
  `accion` varchar(45) NOT NULL,
  `detalle` text NOT NULL,
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `bitacora`
--

INSERT INTO `bitacora` (`id_bitacora`, `id_usuario`, `actor_nombre`, `actor_rol`, `origen`, `tabla_afectada`, `id_registro`, `accion`, `detalle`, `fecha_creacion`) VALUES
(1, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'usuario', 13, 'UPDATE', 'Actualizó cuenta #13 · Alex · apellido paterno: Coordinación → Cortez', '2026-11-30 01:55:02'),
(2, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'usuario', 13, 'UPDATE', 'Actualizó cuenta #13 · Alex · correo actualizada/o', '2026-11-30 01:55:30'),
(3, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 15, 'DELETE', 'Eliminó inscripción #15 · voluntario #101 · capacitación #105 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(4, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 16, 'DELETE', 'Eliminó inscripción #16 · voluntario #102 · capacitación #105 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(5, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 17, 'DELETE', 'Eliminó inscripción #17 · voluntario #101 · capacitación #106 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(6, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 18, 'DELETE', 'Eliminó inscripción #18 · voluntario #102 · capacitación #106 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(7, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 19, 'DELETE', 'Eliminó inscripción #19 · voluntario #103 · capacitación #106 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(8, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 20, 'DELETE', 'Eliminó inscripción #20 · voluntario #104 · capacitación #106 · estado: Confirmada · asistencia: No asistió', '2026-11-30 01:58:37'),
(9, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 21, 'DELETE', 'Eliminó inscripción #21 · voluntario #101 · capacitación #107 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(10, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 22, 'DELETE', 'Eliminó inscripción #22 · voluntario #102 · capacitación #107 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(11, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 23, 'DELETE', 'Eliminó inscripción #23 · voluntario #103 · capacitación #107 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(12, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 24, 'DELETE', 'Eliminó inscripción #24 · voluntario #101 · capacitación #108 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(13, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 25, 'DELETE', 'Eliminó inscripción #25 · voluntario #102 · capacitación #108 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(14, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 26, 'DELETE', 'Eliminó inscripción #26 · voluntario #103 · capacitación #108 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(15, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 27, 'DELETE', 'Eliminó inscripción #27 · voluntario #104 · capacitación #108 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(16, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 28, 'DELETE', 'Eliminó inscripción #28 · voluntario #105 · capacitación #108 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(17, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 29, 'DELETE', 'Eliminó inscripción #29 · voluntario #106 · capacitación #108 · estado: Confirmada · asistencia: No asistió', '2026-11-30 01:58:37'),
(18, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 30, 'DELETE', 'Eliminó inscripción #30 · voluntario #101 · capacitación #109 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(19, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 31, 'DELETE', 'Eliminó inscripción #31 · voluntario #102 · capacitación #109 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(20, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 32, 'DELETE', 'Eliminó inscripción #32 · voluntario #103 · capacitación #109 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(21, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 33, 'DELETE', 'Eliminó inscripción #33 · voluntario #104 · capacitación #109 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(22, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 34, 'DELETE', 'Eliminó inscripción #34 · voluntario #105 · capacitación #109 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(23, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 35, 'DELETE', 'Eliminó inscripción #35 · voluntario #106 · capacitación #109 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(24, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 36, 'DELETE', 'Eliminó inscripción #36 · voluntario #107 · capacitación #109 · estado: Confirmada · asistencia: No asistió', '2026-11-30 01:58:37'),
(25, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 37, 'DELETE', 'Eliminó inscripción #37 · voluntario #101 · capacitación #110 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(26, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 38, 'DELETE', 'Eliminó inscripción #38 · voluntario #102 · capacitación #110 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(27, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 39, 'DELETE', 'Eliminó inscripción #39 · voluntario #103 · capacitación #110 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(28, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 40, 'DELETE', 'Eliminó inscripción #40 · voluntario #104 · capacitación #110 · estado: Confirmada · asistencia: Asistió', '2026-11-30 01:58:37'),
(29, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'inscripcion', 41, 'DELETE', 'Eliminó inscripción #41 · voluntario #105 · capacitación #110 · estado: Confirmada · asistencia: No asistió', '2026-11-30 01:58:37'),
(30, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'voluntario', 101, 'DELETE', 'Eliminó perfil de voluntariado #101 · habilitación: Inactivo', '2026-11-30 01:58:37'),
(31, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'voluntario', 102, 'DELETE', 'Eliminó perfil de voluntariado #102 · habilitación: Inactivo', '2026-11-30 01:58:37'),
(32, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'voluntario', 103, 'DELETE', 'Eliminó perfil de voluntariado #103 · habilitación: Inactivo', '2026-11-30 01:58:37'),
(33, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'voluntario', 104, 'DELETE', 'Eliminó perfil de voluntariado #104 · habilitación: Inactivo', '2026-11-30 01:58:37'),
(34, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'voluntario', 105, 'DELETE', 'Eliminó perfil de voluntariado #105 · habilitación: Inactivo', '2026-11-30 01:58:37'),
(35, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'voluntario', 106, 'DELETE', 'Eliminó perfil de voluntariado #106 · habilitación: Inactivo', '2026-11-30 01:58:37'),
(36, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'voluntario', 107, 'DELETE', 'Eliminó perfil de voluntariado #107 · habilitación: Inactivo', '2026-11-30 01:58:37'),
(37, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'usuario', 101, 'DELETE', 'Eliminó cuenta #101 · Participante · rol: Voluntario · habilitación: Inactivo', '2026-11-30 01:58:37'),
(38, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'usuario', 102, 'DELETE', 'Eliminó cuenta #102 · Participante · rol: Voluntario · habilitación: Inactivo', '2026-11-30 01:58:37'),
(39, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'usuario', 103, 'DELETE', 'Eliminó cuenta #103 · Participante · rol: Voluntario · habilitación: Inactivo', '2026-11-30 01:58:37'),
(40, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'usuario', 104, 'DELETE', 'Eliminó cuenta #104 · Participante · rol: Voluntario · habilitación: Inactivo', '2026-11-30 01:58:37'),
(41, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'usuario', 105, 'DELETE', 'Eliminó cuenta #105 · Participante · rol: Voluntario · habilitación: Inactivo', '2026-11-30 01:58:37'),
(42, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'usuario', 106, 'DELETE', 'Eliminó cuenta #106 · Participante · rol: Voluntario · habilitación: Inactivo', '2026-11-30 01:58:37'),
(43, NULL, 'root@localhost', 'Cuenta técnica', 'SQL directo', 'usuario', 107, 'DELETE', 'Eliminó cuenta #107 · Participante · rol: Voluntario · habilitación: Inactivo', '2026-11-30 01:58:37'),
(44, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'usuario', NULL, 'INICIO_SESION', 'Inició sesión como Administrador.', '2026-11-30 02:40:33'),
(45, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'actividad', NULL, 'CONSULTA', 'Consultó la sección Capacitaciones.', '2026-11-30 02:41:10'),
(46, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'solicitud', NULL, 'CONSULTA', 'Consultó la sección Solicitudes.', '2026-11-30 02:41:11'),
(47, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'voluntario', NULL, 'CONSULTA', 'Consultó la sección Voluntarios.', '2026-11-30 02:41:12'),
(48, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'inscripcion', NULL, 'CONSULTA', 'Consultó la sección Asistencia.', '2026-11-30 02:41:14'),
(49, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'alerta', NULL, 'CONSULTA', 'Consultó la sección Zonas y alertas.', '2026-11-30 02:41:15'),
(50, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'inscripcion', NULL, 'CONSULTA', 'Consultó la sección Reportes.', '2026-11-30 02:41:16'),
(51, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'bitacora', NULL, 'CONSULTA', 'Consultó la sección Bitácora.', '2026-11-30 02:41:16'),
(52, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'actividad', NULL, 'CONSULTA', 'Consultó la sección Contexto ambiental.', '2026-11-30 02:41:40'),
(53, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'usuario', NULL, 'INICIO_SESION', 'Inició sesión como Administrador.', '2026-11-30 02:51:55'),
(54, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'inscripcion', NULL, 'CONSULTA', 'Consultó la sección Estadísticas.', '2026-11-30 02:52:06'),
(55, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'actividad', NULL, 'CONSULTA', 'Consultó la sección Capacitaciones.', '2026-11-30 02:52:08'),
(56, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'solicitud', NULL, 'CONSULTA', 'Consultó la sección Solicitudes.', '2026-11-30 02:52:10'),
(57, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'voluntario', NULL, 'CONSULTA', 'Consultó la sección Voluntarios.', '2026-11-30 02:52:11'),
(58, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'inscripcion', NULL, 'CONSULTA', 'Consultó la sección Asistencia.', '2026-11-30 02:52:13'),
(59, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'alerta', NULL, 'CONSULTA', 'Consultó la sección Zonas y alertas.', '2026-11-30 02:52:16'),
(60, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'inscripcion', NULL, 'CONSULTA', 'Consultó la sección Reportes.', '2026-11-30 02:52:17'),
(61, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'bitacora', NULL, 'CONSULTA', 'Consultó la sección Bitácora.', '2026-11-30 02:52:20'),
(62, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'actividad', NULL, 'CONSULTA', 'Consultó la sección Mapa.', '2026-11-30 02:52:27'),
(63, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'usuario', NULL, 'INICIO_SESION', 'Inició sesión como Administrador.', '2026-11-30 02:57:54'),
(64, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'actividad', NULL, 'CONSULTA', 'Consultó la sección Mapa.', '2026-11-30 02:57:57'),
(65, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'usuario', NULL, 'INICIO_SESION', 'Inició sesión como Administrador.', '2026-11-30 03:17:26'),
(66, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'actividad', NULL, 'CONSULTA', 'Consultó la sección Mapa.', '2026-11-30 03:17:31'),
(67, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'bitacora', NULL, 'CONSULTA', 'Consultó la sección Bitácora.', '2026-11-30 03:18:07'),
(68, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'inscripcion', NULL, 'CONSULTA', 'Consultó la sección Reportes.', '2026-11-30 03:25:00'),
(69, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'alerta', NULL, 'CONSULTA', 'Consultó la sección Zonas y alertas.', '2026-11-30 03:25:00'),
(70, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'inscripcion', NULL, 'CONSULTA', 'Consultó la sección Asistencia.', '2026-11-30 03:25:01'),
(71, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'voluntario', NULL, 'CONSULTA', 'Consultó la sección Voluntarios.', '2026-11-30 03:25:02'),
(72, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'solicitud', NULL, 'CONSULTA', 'Consultó la sección Solicitudes.', '2026-11-30 03:25:03'),
(73, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'actividad', NULL, 'CONSULTA', 'Consultó la sección Capacitaciones.', '2026-11-30 03:25:12'),
(74, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'actividad', NULL, 'CONSULTA', 'Consultó la sección Inicio.', '2026-11-30 03:25:15'),
(75, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'inscripcion', NULL, 'CONSULTA', 'Consultó la sección Estadísticas.', '2026-11-30 03:25:15'),
(76, 1, 'Micaela Salas Rocha', 'Admin', 'VOLTRIA', 'actividad', NULL, 'CONSULTA', 'Consultó la sección Inicio.', '2026-11-30 03:25:25');

--
-- Disparadores `bitacora`
--
DELIMITER $$
CREATE TRIGGER `trg_bitacora_identidad` BEFORE INSERT ON `bitacora` FOR EACH ROW BEGIN
  IF NEW.id_usuario IS NOT NULL THEN
    SET NEW.actor_nombre = COALESCE(@actor_nombre, (SELECT CONCAT_WS(' ', nombre, apellido_paterno, apellido_materno) FROM usuario WHERE id_usuario=NEW.id_usuario));
    SET NEW.actor_rol = COALESCE(@actor_rol, (SELECT rol FROM usuario WHERE id_usuario=NEW.id_usuario));
    SET NEW.origen = IF(@alta_publica=1, 'Registro público', 'VOLTRIA');
  ELSEIF @actor_nombre IS NOT NULL THEN
    SET NEW.actor_nombre=@actor_nombre, NEW.actor_rol=@actor_rol, NEW.origen='VOLTRIA';
  ELSE
    SET NEW.actor_nombre=USER(), NEW.actor_rol='Cuenta técnica', NEW.origen='SQL directo';
  END IF;
END
$$
DELIMITER ;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `inscripcion`
--

CREATE TABLE `inscripcion` (
  `id_inscripcion` int(11) NOT NULL,
  `id_actividad` int(11) NOT NULL,
  `id_voluntario` int(11) NOT NULL,
  `estado` enum('Confirmada','Cancelada','Pendiente') NOT NULL DEFAULT 'Confirmada',
  `asistencia` enum('Pendiente','Asistió','No asistió','Justificado') NOT NULL DEFAULT 'Pendiente',
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `inscripcion`
--

INSERT INTO `inscripcion` (`id_inscripcion`, `id_actividad`, `id_voluntario`, `estado`, `asistencia`, `fecha_creacion`, `fecha_actualizacion`) VALUES
(1, 1, 1, 'Confirmada', 'Asistió', '2026-11-16 00:00:00', '2026-11-16 19:00:00'),
(2, 1, 3, 'Confirmada', 'Asistió', '2026-11-16 00:00:00', '2026-11-16 19:00:00'),
(3, 3, 4, 'Confirmada', 'No asistió', '2026-11-16 00:00:00', '2026-11-18 19:00:00'),
(4, 3, 5, 'Confirmada', 'Asistió', '2026-11-16 00:00:00', '2026-11-18 19:00:00'),
(5, 6, 6, 'Confirmada', 'Justificado', '2026-11-16 00:00:00', '2026-11-17 19:00:00'),
(6, 6, 7, 'Confirmada', 'Asistió', '2026-11-16 00:00:00', '2026-11-17 19:00:00'),
(7, 9, 8, 'Confirmada', 'Asistió', '2026-11-16 00:00:00', '2026-11-20 19:00:00'),
(8, 9, 1, 'Confirmada', 'Asistió', '2026-11-16 00:00:00', '2026-11-20 19:00:00'),
(9, 2, 3, 'Confirmada', 'Pendiente', '2026-11-16 00:00:00', '2026-11-16 00:00:00'),
(10, 2, 4, 'Confirmada', 'Pendiente', '2026-11-16 00:00:00', '2026-11-16 00:00:00'),
(11, 7, 5, 'Confirmada', 'Pendiente', '2026-11-16 00:00:00', '2026-11-16 00:00:00'),
(12, 5, 6, 'Confirmada', 'Pendiente', '2026-11-16 00:00:00', '2026-11-16 00:00:00'),
(13, 2, 7, 'Confirmada', 'Pendiente', '2026-11-16 00:00:00', '2026-11-16 00:00:00'),
(14, 7, 8, 'Cancelada', 'Pendiente', '2026-11-16 00:00:00', '2026-11-22 17:00:00');

--
-- Disparadores `inscripcion`
--
DELIMITER $$
CREATE TRIGGER `trg_inscripcion_delete` AFTER DELETE ON `inscripcion` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'inscripcion', OLD.id_inscripcion, 'DELETE', CONCAT(
    'Eliminó inscripción #',
    OLD.id_inscripcion,
    ' · voluntario #',
    OLD.id_voluntario,
    ' · capacitación #',
    OLD.id_actividad,
    ' · estado: ',
    COALESCE(CAST(OLD.estado AS CHAR), 'sin valor'),
    ' · asistencia: ',
    COALESCE(CAST(OLD.asistencia AS CHAR), 'sin valor')))
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `trg_inscripcion_insert` AFTER INSERT ON `inscripcion` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'inscripcion', NEW.id_inscripcion, 'INSERT', CONCAT(
    'Creó inscripción #',
    NEW.id_inscripcion,
    ' · voluntario #',
    NEW.id_voluntario,
    ' · capacitación #',
    NEW.id_actividad,
    ' · estado: ',
    COALESCE(CAST(NEW.estado AS CHAR), 'sin valor'),
    ' · asistencia: ',
    COALESCE(CAST(NEW.asistencia AS CHAR), 'sin valor')))
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `trg_inscripcion_update` AFTER UPDATE ON `inscripcion` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'inscripcion', NEW.id_inscripcion, 'UPDATE', CONCAT(
    'Actualizó inscripción #',
    NEW.id_inscripcion,
    ' · voluntario #',
    NEW.id_voluntario,
    ' · capacitación #',
    NEW.id_actividad,
    IF(OLD.id_actividad <=> NEW.id_actividad, '', CONCAT(' · capacitación: ',COALESCE(CAST(OLD.id_actividad AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.id_actividad AS CHAR), 'sin valor'))),
    IF(OLD.id_voluntario <=> NEW.id_voluntario, '', CONCAT(' · voluntario: ',COALESCE(CAST(OLD.id_voluntario AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.id_voluntario AS CHAR), 'sin valor'))),
    IF(OLD.estado <=> NEW.estado, '', CONCAT(' · estado: ',COALESCE(CAST(OLD.estado AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.estado AS CHAR), 'sin valor'))),
    IF(OLD.asistencia <=> NEW.asistencia, '', CONCAT(' · asistencia: ',COALESCE(CAST(OLD.asistencia AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.asistencia AS CHAR), 'sin valor')))))
$$
DELIMITER ;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `solicitud`
--

CREATE TABLE `solicitud` (
  `id_solicitud` int(11) NOT NULL,
  `id_voluntario` int(11) NOT NULL,
  `id_usuario_revisor` int(11) DEFAULT NULL,
  `motivo` varchar(200) NOT NULL,
  `estado` enum('Aprobada','Pendiente','Rechazada') NOT NULL DEFAULT 'Pendiente',
  `fecha_resolucion` datetime DEFAULT NULL,
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `solicitud`
--

INSERT INTO `solicitud` (`id_solicitud`, `id_voluntario`, `id_usuario_revisor`, `motivo`, `estado`, `fecha_resolucion`, `fecha_creacion`, `fecha_actualizacion`) VALUES
(1, 1, 1, 'Apoyar los talleres de prevención.', 'Aprobada', '2026-11-05 09:00:00', '2026-11-03 17:00:00', '2026-11-05 17:00:00'),
(2, 2, NULL, 'Participar en las capacitaciones de mi zona.', 'Pendiente', NULL, '2026-11-03 17:00:00', '2026-11-03 17:00:00'),
(3, 3, 1, 'Colaborar en el registro de asistencia.', 'Aprobada', '2026-11-05 09:00:00', '2026-11-03 17:00:00', '2026-11-05 17:00:00'),
(4, 4, 1, 'Aprender sobre el cuidado del bosque.', 'Aprobada', '2026-11-05 09:00:00', '2026-11-03 17:00:00', '2026-11-05 17:00:00'),
(5, 5, 1, 'Ayudar a organizar los materiales.', 'Aprobada', '2026-11-05 09:00:00', '2026-11-03 17:00:00', '2026-11-05 17:00:00'),
(6, 6, 1, 'Conocer los canales de aviso.', 'Aprobada', '2026-11-05 09:00:00', '2026-11-03 17:00:00', '2026-11-05 17:00:00'),
(7, 7, 1, 'Apoyar al equipo de capacitación.', 'Aprobada', '2026-11-05 09:00:00', '2026-11-03 17:00:00', '2026-11-05 17:00:00'),
(8, 8, 1, 'Colaborar en la difusión comunitaria.', 'Aprobada', '2026-11-05 09:00:00', '2026-11-03 17:00:00', '2026-11-05 17:00:00'),
(9, 9, NULL, 'Participar en las prácticas de registro.', 'Pendiente', NULL, '2026-11-03 17:00:00', '2026-11-03 17:00:00'),
(10, 10, 1, 'Aprender a consultar los avisos de mi zona.', 'Rechazada', '2026-11-05 09:00:00', '2026-11-03 17:00:00', '2026-11-05 17:00:00');

--
-- Disparadores `solicitud`
--
DELIMITER $$
CREATE TRIGGER `trg_solicitud_delete` AFTER DELETE ON `solicitud` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'solicitud', OLD.id_solicitud, 'DELETE', CONCAT(
    'Eliminó solicitud #',
    OLD.id_solicitud,
    ' · voluntario #',
    OLD.id_voluntario,
    ' · estado: ',
    COALESCE(CAST(OLD.estado AS CHAR), 'sin valor')))
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `trg_solicitud_insert` AFTER INSERT ON `solicitud` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'solicitud', NEW.id_solicitud, 'INSERT', CONCAT(
    'Creó solicitud #',
    NEW.id_solicitud,
    ' · voluntario #',
    NEW.id_voluntario,
    ' · estado: ',
    COALESCE(CAST(NEW.estado AS CHAR), 'sin valor')))
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `trg_solicitud_update` AFTER UPDATE ON `solicitud` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'solicitud', NEW.id_solicitud, 'UPDATE', CONCAT(
    'Actualizó solicitud #',
    NEW.id_solicitud,
    ' · voluntario #',
    NEW.id_voluntario,
    IF(OLD.id_voluntario <=> NEW.id_voluntario, '', CONCAT(' · voluntario: ',COALESCE(CAST(OLD.id_voluntario AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.id_voluntario AS CHAR), 'sin valor'))),
    IF(OLD.estado <=> NEW.estado, '', CONCAT(' · estado: ',COALESCE(CAST(OLD.estado AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.estado AS CHAR), 'sin valor'))),
    IF(OLD.id_usuario_revisor <=> NEW.id_usuario_revisor, '', CONCAT(' · revisor: ',COALESCE(CAST(OLD.id_usuario_revisor AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.id_usuario_revisor AS CHAR), 'sin valor'))),
    IF(OLD.fecha_resolucion <=> NEW.fecha_resolucion, '', CONCAT(' · fecha resolucion: ',COALESCE(CAST(OLD.fecha_resolucion AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.fecha_resolucion AS CHAR), 'sin valor'))),
    IF(OLD.motivo <=> NEW.motivo, '', ' · motivo actualizada/o')))
$$
DELIMITER ;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuario`
--

CREATE TABLE `usuario` (
  `id_usuario` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `apellido_paterno` varchar(30) NOT NULL,
  `apellido_materno` varchar(30) DEFAULT NULL,
  `genero` enum('Masculino','Femenino','Otro') NOT NULL,
  `correo` varchar(120) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `rol` enum('Superadmin','Admin','Voluntario','Usuario','Coordinador') NOT NULL DEFAULT 'Voluntario',
  `activo` tinyint(4) NOT NULL DEFAULT 1,
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `usuario`
--

INSERT INTO `usuario` (`id_usuario`, `nombre`, `apellido_paterno`, `apellido_materno`, `genero`, `correo`, `password_hash`, `rol`, `activo`, `fecha_creacion`, `fecha_actualizacion`) VALUES
(1, 'Micaela', 'Salas', 'Rocha', 'Femenino', 'salas.r.micaela@gmail.com', '$2b$12$J423RIZb82Atyph.x7J8t.eO1ExMFqJmbx6Xt6xB7F8rDpVUIBRoG', 'Admin', 1, '2026-11-02 17:00:00', '2026-11-02 17:00:00'),
(2, 'Ana', 'Rojas', 'Vera', 'Femenino', 'rojas.v.ana@hotmail.com', '$2b$12$jlRRcEUgQbE2xG2dnryTnumsJV/gYzPbdDac.vAnrHdlHpKjoW/dG', 'Voluntario', 1, '2026-11-02 17:00:00', '2026-11-05 17:00:00'),
(3, 'Leo', 'Luna', 'Ríos', 'Masculino', 'luna.r.leo@gmail.com', '$2b$12$yuLO3eK4m88UUbRtRspQreE66TbCLh9CbzNExxLsQn5CTh6KTllVi', 'Usuario', 1, '2026-11-02 17:00:00', '2026-11-02 17:00:00'),
(4, 'Elena', 'Ruiz', 'Paz', 'Femenino', 'ruiz.p.elena@hotmail.com', '$2b$12$.q5wDEzK.HB50i09UgydQOUYdP.2lTyp92.mzAnlbLtfBxQabJ.tC', 'Voluntario', 1, '2026-11-02 17:00:00', '2026-11-05 17:00:00'),
(5, 'Mateo', 'Prado', 'Lara', 'Masculino', 'prado.l.mateo@gmail.com', '$2b$12$fuq2SO3/vk9NV.1ydQ898OjA.irIrW3aTvZLIPksL78ysELMPv.TO', 'Voluntario', 1, '2026-11-02 17:00:00', '2026-11-05 17:00:00'),
(6, 'Nora', 'Molina', 'Cano', 'Femenino', 'molina.c.nora@hotmail.com', '$2b$12$BN/A3M94dfyLxbd.x7DDturlY0dTARC0oLNTVPi6BVgrQrFo0uAb2', 'Voluntario', 1, '2026-11-02 17:00:00', '2026-11-05 17:00:00'),
(7, 'Simón', 'Vega', 'Díaz', 'Masculino', 'vega.d.simon@gmail.com', '$2b$12$j7Nn6AP6NsybU4BT0Nn5c./UTcce66Uwo1Y1IJAJl2MrJ51u7zsAS', 'Voluntario', 1, '2026-11-02 17:00:00', '2026-11-05 17:00:00'),
(8, 'Lina', 'Soto', 'Peña', 'Femenino', 'soto.p.lina@hotmail.com', '$2b$12$ozSpeQErwx/vHf00t3ScFeR.AMte5VbHqFFF0/KZIMeqvliGbnTV2', 'Voluntario', 1, '2026-11-02 17:00:00', '2026-11-05 17:00:00'),
(9, 'Bruno', 'Leal', 'Mesa', 'Masculino', 'leal.m.bruno@gmail.com', '$2b$12$9VECVSwtoBoHxg9kHWQEnONQAICkzJdlnm3z6LAOGTWlorxVLiM6y', 'Voluntario', 1, '2026-11-02 17:00:00', '2026-11-05 17:00:00'),
(10, 'Inés', 'Roca', 'Siles', 'Femenino', 'roca.s.ines@hotmail.com', '$2b$12$jJolMUP7x11USD8VApgu/O4jtUZii2IIYa6AG.QOwthGqli.fEfgi', 'Usuario', 1, '2026-11-02 17:00:00', '2026-11-02 17:00:00'),
(11, 'Joel', 'Silva', 'Rey', 'Masculino', 'silva.r.joel@gmail.com', '$2b$12$URJCoEDp9Lg/L/jYUf8llO5Y7qbMr6qJ2VdatpaPNOJRRwNp6Epz6', 'Usuario', 1, '2026-11-02 17:00:00', '2026-11-02 17:00:00'),
(12, 'Mara', 'Solís', 'Cruz', 'Femenino', 'solis.c.mara@hotmail.com', '$2b$12$DzbLwVG2jzBj3zptToMmJOajuQZO7VVqUBKFd/pOKbLEPdYQ1FZeW', 'Usuario', 1, '2026-11-02 17:00:00', '2026-11-02 17:00:00'),
(13, 'Alex', 'Cortez', NULL, 'Otro', 'alex123corz@gmail.com', '$2b$12$yLACwro2rXZPCq7uWAPRxu8eMGLqIyUuweFHLwd24Ogoum3GJ1UhG', 'Coordinador', 1, '2026-11-30 01:54:00', '2026-11-30 01:55:30');

--
-- Disparadores `usuario`
--
DELIMITER $$
CREATE TRIGGER `trg_usuario_delete` AFTER DELETE ON `usuario` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'usuario', OLD.id_usuario, 'DELETE', CONCAT(
    'Eliminó cuenta #',
    OLD.id_usuario,
    ' · ',
    COALESCE(CAST(OLD.nombre AS CHAR), 'sin valor'),
    ' · rol: ',
    COALESCE(CAST(OLD.rol AS CHAR), 'sin valor'),
    ' · habilitación: ',
    IF(OLD.activo=1,'Activo','Inactivo')))
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `trg_usuario_insert` AFTER INSERT ON `usuario` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES (IF(@alta_publica=1 AND @usuario_actual IS NULL, NEW.id_usuario, (SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual)), 'usuario', NEW.id_usuario, 'INSERT', CONCAT(
    'Creó cuenta #',
    NEW.id_usuario,
    ' · ',
    COALESCE(CAST(NEW.nombre AS CHAR), 'sin valor'),
    ' · rol: ',
    COALESCE(CAST(NEW.rol AS CHAR), 'sin valor'),
    ' · habilitación: ',
    IF(NEW.activo=1,'Activo','Inactivo')))
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `trg_usuario_update` AFTER UPDATE ON `usuario` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'usuario', NEW.id_usuario, 'UPDATE', CONCAT(
    'Actualizó cuenta #',
    NEW.id_usuario,
    ' · ',
    COALESCE(CAST(NEW.nombre AS CHAR), 'sin valor'),
    IF(OLD.nombre <=> NEW.nombre, '', CONCAT(' · nombre: ',COALESCE(CAST(OLD.nombre AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.nombre AS CHAR), 'sin valor'))),
    IF(OLD.apellido_paterno <=> NEW.apellido_paterno, '', CONCAT(' · apellido paterno: ',COALESCE(CAST(OLD.apellido_paterno AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.apellido_paterno AS CHAR), 'sin valor'))),
    IF(OLD.apellido_materno <=> NEW.apellido_materno, '', CONCAT(' · apellido materno: ',COALESCE(CAST(OLD.apellido_materno AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.apellido_materno AS CHAR), 'sin valor'))),
    IF(OLD.genero <=> NEW.genero, '', CONCAT(' · genero: ',COALESCE(CAST(OLD.genero AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.genero AS CHAR), 'sin valor'))),
    IF(OLD.correo <=> NEW.correo, '', ' · correo actualizada/o'),
    IF(OLD.password_hash <=> NEW.password_hash, '', ' · credencial actualizada/o'),
    IF(OLD.rol <=> NEW.rol, '', CONCAT(' · rol: ',COALESCE(CAST(OLD.rol AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.rol AS CHAR), 'sin valor'))),
    IF(OLD.activo <=> NEW.activo, '', CONCAT(' · habilitación: ',IF(OLD.activo=1,'Activo','Inactivo'),' → ',IF(NEW.activo=1,'Activo','Inactivo')))))
$$
DELIMITER ;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `voluntario`
--

CREATE TABLE `voluntario` (
  `id_voluntario` int(11) NOT NULL,
  `id_usuario` int(11) NOT NULL,
  `fecha_nacimiento` date NOT NULL,
  `carnet_identidad` varchar(25) NOT NULL,
  `disponibilidad` varchar(120) NOT NULL,
  `telefono` varchar(20) NOT NULL,
  `activo` tinyint(4) NOT NULL DEFAULT 1,
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `voluntario`
--

INSERT INTO `voluntario` (`id_voluntario`, `id_usuario`, `fecha_nacimiento`, `carnet_identidad`, `disponibilidad`, `telefono`, `activo`, `fecha_creacion`, `fecha_actualizacion`) VALUES
(1, 2, '1996-05-04', '13349835', 'Sábados por la mañana', '71265019', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(2, 3, '1997-05-05', '14826591', 'Viernes por la tarde', '71265038', 0, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(3, 4, '1998-05-06', '12574103', 'Entre semana', '71265057', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(4, 5, '1999-05-07', '13683072', 'Domingos', '71265076', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(5, 6, '2000-05-08', '14297618', 'Lunes y miércoles', '71265095', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(6, 7, '2001-05-09', '15820463', 'Sábados por la mañana', '71265114', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(7, 8, '2002-05-10', '12935648', 'Viernes por la tarde', '71265133', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(8, 9, '2003-05-11', '14480927', 'Entre semana', '71265152', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(9, 10, '2004-05-12', '13751904', 'Domingos', '71265171', 0, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(10, 11, '2005-05-13', '15067382', 'Lunes y miércoles', '71265190', 0, '2026-11-16 17:00:00', '2026-11-16 17:00:00');

--
-- Disparadores `voluntario`
--
DELIMITER $$
CREATE TRIGGER `trg_voluntario_delete` AFTER DELETE ON `voluntario` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'voluntario', OLD.id_voluntario, 'DELETE', CONCAT(
    'Eliminó perfil de voluntariado #',
    OLD.id_voluntario,
    ' · habilitación: ',
    IF(OLD.activo=1,'Activo','Inactivo')))
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `trg_voluntario_insert` AFTER INSERT ON `voluntario` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'voluntario', NEW.id_voluntario, 'INSERT', CONCAT(
    'Creó perfil de voluntariado #',
    NEW.id_voluntario,
    ' · habilitación: ',
    IF(NEW.activo=1,'Activo','Inactivo')))
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `trg_voluntario_update` AFTER UPDATE ON `voluntario` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'voluntario', NEW.id_voluntario, 'UPDATE', CONCAT(
    'Actualizó perfil de voluntariado #',
    NEW.id_voluntario,
    IF(OLD.id_usuario <=> NEW.id_usuario, '', CONCAT(' · cuenta: ',COALESCE(CAST(OLD.id_usuario AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.id_usuario AS CHAR), 'sin valor'))),
    IF(OLD.fecha_nacimiento <=> NEW.fecha_nacimiento, '', ' · fecha nacimiento actualizada/o'),
    IF(OLD.carnet_identidad <=> NEW.carnet_identidad, '', ' · carnet actualizada/o'),
    IF(OLD.disponibilidad <=> NEW.disponibilidad, '', CONCAT(' · disponibilidad: ',COALESCE(CAST(OLD.disponibilidad AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.disponibilidad AS CHAR), 'sin valor'))),
    IF(OLD.telefono <=> NEW.telefono, '', ' · telefono actualizada/o'),
    IF(OLD.activo <=> NEW.activo, '', CONCAT(' · habilitación: ',IF(OLD.activo=1,'Activo','Inactivo'),' → ',IF(NEW.activo=1,'Activo','Inactivo')))))
$$
DELIMITER ;

-- --------------------------------------------------------

--
-- Estructura Stand-in para la vista `v_bitacora_lectura`
-- (Véase abajo para la vista actual)
--
CREATE TABLE `v_bitacora_lectura` (
`id_bitacora` int(11)
,`fecha_creacion` timestamp
,`id_usuario` int(11)
,`quien` varchar(200)
,`rol` varchar(45)
,`origen` varchar(32)
,`tabla_afectada` varchar(45)
,`id_registro` int(11)
,`accion` varchar(45)
,`operacion` varchar(45)
,`detalle` text
);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `zona`
--

CREATE TABLE `zona` (
  `id_zona` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `departamento` enum('BN','CB','CH','LP','OR','PD','PT','SC','TJ') NOT NULL DEFAULT 'SC',
  `municipio` varchar(60) NOT NULL DEFAULT 'San Ignacio de Velasco',
  `activo` tinyint(4) NOT NULL DEFAULT 1,
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `zona`
--

INSERT INTO `zona` (`id_zona`, `nombre`, `departamento`, `municipio`, `activo`, `fecha_creacion`, `fecha_actualizacion`) VALUES
(1, 'Zona urbana', 'SC', 'San Ignacio de Velasco', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(2, 'Zona norte', 'SC', 'San Ignacio de Velasco', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(3, 'Zona rural sur', 'SC', 'San Ignacio de Velasco', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(4, 'Sector este', 'SC', 'San Ignacio de Velasco', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(5, 'Sector oeste', 'SC', 'San Ignacio de Velasco', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(6, 'Sector ribereño', 'SC', 'San Ignacio de Velasco', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(7, 'Sector del mirador', 'SC', 'San Ignacio de Velasco', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(8, 'Sector de la laguna', 'SC', 'San Ignacio de Velasco', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(9, 'Sector del vivero', 'SC', 'San Ignacio de Velasco', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00'),
(10, 'Sector del sendero', 'SC', 'San Ignacio de Velasco', 1, '2026-11-16 17:00:00', '2026-11-16 17:00:00');

--
-- Disparadores `zona`
--
DELIMITER $$
CREATE TRIGGER `trg_zona_delete` AFTER DELETE ON `zona` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'zona', OLD.id_zona, 'DELETE', CONCAT(
    'Eliminó zona #',
    OLD.id_zona,
    ' · ',
    COALESCE(CAST(OLD.nombre AS CHAR), 'sin valor'),
    ' · municipio: ',
    COALESCE(CAST(OLD.municipio AS CHAR), 'sin valor'),
    ' · habilitación: ',
    IF(OLD.activo=1,'Activo','Inactivo')))
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `trg_zona_insert` AFTER INSERT ON `zona` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'zona', NEW.id_zona, 'INSERT', CONCAT(
    'Creó zona #',
    NEW.id_zona,
    ' · ',
    COALESCE(CAST(NEW.nombre AS CHAR), 'sin valor'),
    ' · municipio: ',
    COALESCE(CAST(NEW.municipio AS CHAR), 'sin valor'),
    ' · habilitación: ',
    IF(NEW.activo=1,'Activo','Inactivo')))
$$
DELIMITER ;
DELIMITER $$
CREATE TRIGGER `trg_zona_update` AFTER UPDATE ON `zona` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'zona', NEW.id_zona, 'UPDATE', CONCAT(
    'Actualizó zona #',
    NEW.id_zona,
    ' · ',
    COALESCE(CAST(NEW.nombre AS CHAR), 'sin valor'),
    IF(OLD.nombre <=> NEW.nombre, '', CONCAT(' · nombre: ',COALESCE(CAST(OLD.nombre AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.nombre AS CHAR), 'sin valor'))),
    IF(OLD.municipio <=> NEW.municipio, '', CONCAT(' · municipio: ',COALESCE(CAST(OLD.municipio AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.municipio AS CHAR), 'sin valor'))),
    IF(OLD.departamento <=> NEW.departamento, '', CONCAT(' · departamento: ',COALESCE(CAST(OLD.departamento AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.departamento AS CHAR), 'sin valor'))),
    IF(OLD.activo <=> NEW.activo, '', CONCAT(' · habilitación: ',IF(OLD.activo=1,'Activo','Inactivo'),' → ',IF(NEW.activo=1,'Activo','Inactivo')))))
$$
DELIMITER ;

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `actividad`
--
ALTER TABLE `actividad`
  ADD PRIMARY KEY (`id_actividad`),
  ADD KEY `fk_actividad_zona` (`id_zona`),
  ADD KEY `fk_actividad_alerta` (`id_alerta`);

--
-- Indices de la tabla `alerta`
--
ALTER TABLE `alerta`
  ADD PRIMARY KEY (`id_alerta`),
  ADD KEY `fk_alerta_zona` (`id_zona`);

--
-- Indices de la tabla `bitacora`
--
ALTER TABLE `bitacora`
  ADD PRIMARY KEY (`id_bitacora`),
  ADD KEY `fk_bitacora_usuario_idx` (`id_usuario`);

--
-- Indices de la tabla `inscripcion`
--
ALTER TABLE `inscripcion`
  ADD PRIMARY KEY (`id_inscripcion`),
  ADD UNIQUE KEY `uq_inscripcion_actividad_voluntario` (`id_actividad`,`id_voluntario`),
  ADD KEY `fk_inscripcion_voluntario` (`id_voluntario`);

--
-- Indices de la tabla `solicitud`
--
ALTER TABLE `solicitud`
  ADD PRIMARY KEY (`id_solicitud`),
  ADD KEY `fk_solicitud_voluntario` (`id_voluntario`),
  ADD KEY `fk_solicitud_usuario_revisor` (`id_usuario_revisor`);

--
-- Indices de la tabla `usuario`
--
ALTER TABLE `usuario`
  ADD PRIMARY KEY (`id_usuario`),
  ADD UNIQUE KEY `uq_usuario_correo` (`correo`);

--
-- Indices de la tabla `voluntario`
--
ALTER TABLE `voluntario`
  ADD PRIMARY KEY (`id_voluntario`),
  ADD UNIQUE KEY `uq_voluntario_usuario` (`id_usuario`),
  ADD UNIQUE KEY `uq_voluntario_carnet_identidad` (`carnet_identidad`),
  ADD UNIQUE KEY `uq_voluntario_telefono` (`telefono`);

--
-- Indices de la tabla `zona`
--
ALTER TABLE `zona`
  ADD PRIMARY KEY (`id_zona`),
  ADD UNIQUE KEY `uq_zona_nombre` (`municipio`,`nombre`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `actividad`
--
ALTER TABLE `actividad`
  MODIFY `id_actividad` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `alerta`
--
ALTER TABLE `alerta`
  MODIFY `id_alerta` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `bitacora`
--
ALTER TABLE `bitacora`
  MODIFY `id_bitacora` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=77;

--
-- AUTO_INCREMENT de la tabla `inscripcion`
--
ALTER TABLE `inscripcion`
  MODIFY `id_inscripcion` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=42;

--
-- AUTO_INCREMENT de la tabla `solicitud`
--
ALTER TABLE `solicitud`
  MODIFY `id_solicitud` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT de la tabla `usuario`
--
ALTER TABLE `usuario`
  MODIFY `id_usuario` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=108;

--
-- AUTO_INCREMENT de la tabla `voluntario`
--
ALTER TABLE `voluntario`
  MODIFY `id_voluntario` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=108;

--
-- AUTO_INCREMENT de la tabla `zona`
--
ALTER TABLE `zona`
  MODIFY `id_zona` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

-- --------------------------------------------------------

--
-- Estructura para la vista `v_bitacora_lectura`
--
DROP TABLE IF EXISTS `v_bitacora_lectura`;

CREATE ALGORITHM=UNDEFINED DEFINER=`root`@`localhost` SQL SECURITY DEFINER VIEW `v_bitacora_lectura`  AS SELECT `b`.`id_bitacora` AS `id_bitacora`, `b`.`fecha_creacion` AS `fecha_creacion`, `b`.`id_usuario` AS `id_usuario`, coalesce(`b`.`actor_nombre`,if(`u`.`id_usuario` is null,NULL,concat_ws(' ',`u`.`nombre`,`u`.`apellido_paterno`,`u`.`apellido_materno`)),concat('Cuenta histórica #',`b`.`id_usuario`),'Sin actor documentado') AS `quien`, coalesce(`b`.`actor_rol`,if(`u`.`rol` is null,NULL,concat(`u`.`rol`,' (actual)')),'Sin rol documentado') AS `rol`, coalesce(`b`.`origen`,if(`u`.`id_usuario` is null,'Histórico','Histórico · identidad actual')) AS `origen`, `b`.`tabla_afectada` AS `tabla_afectada`, `b`.`id_registro` AS `id_registro`, `b`.`accion` AS `accion`, CASE `operacion` WHEN 'INSERT' THEN 'Creación' WHEN 'UPDATE' THEN 'Modificación' WHEN 'DELETE' THEN 'Eliminación' WHEN 'INICIO_SESION' THEN 'Inicio de sesión' WHEN 'CIERRE_SESION' THEN 'Cierre de sesión' WHEN 'CONSULTA' THEN 'Consulta' ELSE `b`.`accion` AS `end` END FROM (`bitacora` `b` left join `usuario` `u` on(`u`.`id_usuario` = `b`.`id_usuario`)) ;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `actividad`
--
ALTER TABLE `actividad`
  ADD CONSTRAINT `fk_actividad_alerta` FOREIGN KEY (`id_alerta`) REFERENCES `alerta` (`id_alerta`),
  ADD CONSTRAINT `fk_actividad_zona` FOREIGN KEY (`id_zona`) REFERENCES `zona` (`id_zona`);

--
-- Filtros para la tabla `alerta`
--
ALTER TABLE `alerta`
  ADD CONSTRAINT `fk_alerta_zona` FOREIGN KEY (`id_zona`) REFERENCES `zona` (`id_zona`);

--
-- Filtros para la tabla `bitacora`
--
ALTER TABLE `bitacora`
  ADD CONSTRAINT `fk_bitacora_usuario` FOREIGN KEY (`id_usuario`) REFERENCES `usuario` (`id_usuario`) ON DELETE SET NULL ON UPDATE CASCADE;

--
-- Filtros para la tabla `inscripcion`
--
ALTER TABLE `inscripcion`
  ADD CONSTRAINT `fk_inscripcion_actividad` FOREIGN KEY (`id_actividad`) REFERENCES `actividad` (`id_actividad`),
  ADD CONSTRAINT `fk_inscripcion_voluntario` FOREIGN KEY (`id_voluntario`) REFERENCES `voluntario` (`id_voluntario`);

--
-- Filtros para la tabla `solicitud`
--
ALTER TABLE `solicitud`
  ADD CONSTRAINT `fk_solicitud_usuario_revisor` FOREIGN KEY (`id_usuario_revisor`) REFERENCES `usuario` (`id_usuario`),
  ADD CONSTRAINT `fk_solicitud_voluntario` FOREIGN KEY (`id_voluntario`) REFERENCES `voluntario` (`id_voluntario`);

--
-- Filtros para la tabla `voluntario`
--
ALTER TABLE `voluntario`
  ADD CONSTRAINT `fk_voluntario_usuario` FOREIGN KEY (`id_usuario`) REFERENCES `usuario` (`id_usuario`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
