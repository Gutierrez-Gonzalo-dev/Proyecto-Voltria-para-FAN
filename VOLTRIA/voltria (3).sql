CREATE DATABASE `voltria_mvc` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE `voltria_mvc`;

SET SQL_MODE = "STRICT_TRANS_TABLES,NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "-04:00";

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

CREATE TABLE `actividad` (
  `id_actividad` int(11) NOT NULL,
  `id_zona` int(11) NOT NULL,
  `id_alerta` int(11) DEFAULT NULL,
  `nombre` varchar(120) NOT NULL,
  `fecha_actividad` datetime NOT NULL,
  `id_sala` int(11) NOT NULL,
  `cupo` int(11) NOT NULL,
  `estado` enum('Próximamente','Inscripciones abiertas','En curso','Finalizada','Cancelada') NOT NULL DEFAULT 'Próximamente',
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `latitud` decimal(10,8) DEFAULT NULL,
  `longitud` decimal(11,8) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `actividad` (`id_actividad`, `id_zona`, `id_alerta`, `nombre`, `fecha_actividad`, `id_sala`, `cupo`, `estado`, `fecha_creacion`, `fecha_actualizacion`, `latitud`, `longitud`) VALUES
('1', '1', '1', 'Orientación al voluntariado', '2026-11-22 09:00:00', '1', '13', 'Finalizada', '2026-11-21 10:02:00', '2026-11-22 11:11:00', '-16.37980000', '-60.96730000'),
('2', '2', '2', 'Comunicación de alertas', '2026-12-05 09:30:00', '2', '14', 'Finalizada', '2026-11-21 10:06:00', '2026-12-07 23:01:00', '-16.36870000', '-60.96410000'),
('3', '3', NULL, 'Lectura del mapa comunitario', '2026-11-23 14:15:00', '3', '15', 'Finalizada', '2026-11-21 10:10:00', '2026-11-23 16:28:00', '-16.38810000', '-60.96170000'),
('4', '4', '4', 'Prevención en el bosque', '2026-12-07 10:00:00', '4', '16', 'Finalizada', '2026-11-21 10:14:00', '2026-12-07 23:03:00', '-16.37640000', '-60.95320000'),
('5', '5', '5', 'Cuidado de áreas verdes', '2026-12-03 08:00:00', '5', '17', 'Finalizada', '2026-11-21 10:18:00', '2026-12-07 23:04:00', '-16.38120000', '-60.97480000'),
('6', '6', NULL, 'Organización del voluntariado', '2026-11-24 10:30:00', '6', '18', 'Finalizada', '2026-11-21 10:22:00', '2026-11-24 12:46:00', '-16.39240000', '-60.97020000'),
('7', '7', '7', 'Registro de observaciones', '2026-12-06 14:15:00', '7', '19', 'Finalizada', '2026-11-21 10:26:00', '2026-12-07 23:06:00', '-16.36590000', '-60.95380000'),
('8', '8', '8', 'Preparación comunitaria', '2026-12-08 15:00:00', '8', '20', 'Inscripciones abiertas', '2026-11-21 10:30:00', '2026-12-07 23:07:30', '-16.37210000', '-60.97540000'),
('9', '9', NULL, 'Educación climática', '2026-11-25 15:10:00', '9', '21', 'Finalizada', '2026-11-21 10:34:00', '2026-11-25 17:29:00', '-16.38440000', '-60.95630000'),
('10', '10', '10', 'Participación por zonas', '2026-12-04 11:20:00', '10', '22', 'Cancelada', '2026-11-21 10:38:00', '2026-12-01 09:31:00', '-16.39060000', '-60.97910000'),
('105', '1', NULL, 'Cartografía comunitaria', '2026-11-26 09:20:00', '11', '10', 'Finalizada', '2026-11-21 10:42:00', '2026-11-26 11:41:00', '-16.37530000', '-60.96960000'),
('106', '2', NULL, 'Lectura de alertas', '2026-11-27 14:00:00', '12', '10', 'Finalizada', '2026-11-21 10:46:00', '2026-11-27 16:22:00', '-16.36650000', '-60.96190000'),
('107', '3', NULL, 'Educación climática', '2026-11-28 10:10:00', '13', '10', 'Finalizada', '2026-11-21 10:50:00', '2026-11-28 12:33:00', '-16.38660000', '-60.96540000'),
('108', '1', NULL, 'Prevención comunitaria', '2026-11-29 15:30:00', '11', '10', 'Finalizada', '2026-11-21 10:54:00', '2026-11-29 17:54:00', '-16.37530000', '-60.96960000'),
('109', '2', NULL, 'Cuidado del bosque', '2026-11-30 09:45:00', '12', '10', 'Finalizada', '2026-11-21 10:58:00', '2026-11-30 12:10:00', '-16.36650000', '-60.96190000'),
('110', '3', NULL, 'Organización del voluntariado', '2026-12-02 11:05:00', '13', '10', 'Finalizada', '2026-11-21 11:02:00', '2026-12-02 13:31:00', '-16.38660000', '-60.96540000'),
('111', '1', NULL, 'Introducción a la conservación', '2026-11-29 09:30:00', '14', '16', 'Finalizada', '2026-11-26 09:04:00', '2026-11-29 11:20:00', '-16.37380000', '-60.96470000'),
('112', '2', NULL, 'Registro de participación comunitaria', '2026-12-02 14:00:00', '15', '20', 'Finalizada', '2026-11-26 09:15:00', '2026-12-02 16:15:00', '-16.36920000', '-60.97090000'),
('113', '4', NULL, 'Educación ambiental y prevención', '2026-12-06 10:15:00', '16', '15', 'Finalizada', '2026-11-26 09:26:00', '2026-12-07 23:18:00', '-16.38290000', '-60.95380000'),
('114', '6', NULL, 'Organización de jornadas comunitarias', '2026-12-09 15:20:00', '17', '12', 'Inscripciones abiertas', '2026-11-26 09:37:00', '2026-12-07 23:19:30', '-16.39410000', '-60.96340000');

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
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `alerta` (`id_alerta`, `id_zona`, `fecha_hora`, `tipo`, `fuente`, `referencia`, `latitud`, `longitud`, `estado`, `area_ha`, `detalles`, `fecha_verificacion`, `activo`, `fecha_creacion`, `fecha_actualizacion`) VALUES
('1', '1', '2026-11-19 11:07:00', 'Humo', 'Aviso vecinal', 'Borde de la zona urbana', '-16.38580000', '-60.97400000', 'Verificada', '0.1000', 'Presencia de humo leve cerca del área de vegetación.', '2026-11-19 11:56:00', '1', '2026-11-19 11:16:00', '2026-11-19 12:01:00'),
('2', '2', '2026-11-19 12:10:00', 'Quema reportada', 'Reporte comunitario', 'Camino de acceso norte', '-16.36220000', '-60.96850000', 'Pendiente', NULL, 'Aviso de quema de vegetación; extensión pendiente de revisión.', NULL, '1', '2026-11-19 12:19:00', '2026-11-19 12:25:00'),
('3', '3', '2026-11-19 13:13:00', 'Incendio reportado', 'Observación en terreno', 'Área boscosa del sector sur', '-16.40020000', '-60.96370000', 'Verificada', '0.3000', 'Se identificó un área afectada y se registró su extensión estimada.', '2026-11-19 14:04:00', '1', '2026-11-19 13:22:00', '2026-11-19 14:11:00'),
('4', '4', '2026-11-19 14:16:00', 'Humo', 'Aviso vecinal', 'Camino del sector este', '-16.37920000', '-60.94270000', 'Pendiente', NULL, 'Columna de humo observada en las inmediaciones del camino.', NULL, '1', '2026-11-19 14:25:00', '2026-11-19 14:33:00'),
('5', '5', '2026-11-19 15:19:00', 'Quema reportada', 'Reporte comunitario', 'Borde del sector oeste', '-16.37450000', '-60.98980000', 'Verificada', '0.5000', 'Se registraron indicios de quema en vegetación baja.', '2026-11-19 16:12:00', '1', '2026-11-19 15:28:00', '2026-11-19 16:21:00'),
('6', '6', '2026-11-20 11:22:00', 'Incendio reportado', 'Aviso comunitario', 'Área próxima al sector ribereño', '-16.39780000', '-60.98010000', 'Pendiente', NULL, 'Reporte de incendio de vegetación pendiente de verificación.', NULL, '1', '2026-11-20 11:31:00', '2026-11-20 11:41:00'),
('7', '7', '2026-11-20 12:25:00', 'Humo', 'Observación en terreno', 'Entorno del mirador', '-16.35770000', '-60.95190000', 'Verificada', '0.7000', 'Humo visible sobre la vegetación; área afectada estimada.', '2026-11-20 13:20:00', '1', '2026-11-20 12:34:00', '2026-11-20 13:31:00'),
('8', '8', '2026-11-20 13:28:00', 'Quema reportada', 'Aviso vecinal', 'Acceso al sector de la laguna', '-16.36640000', '-60.98120000', 'Pendiente', NULL, 'Reporte de quema en un área próxima al acceso.', NULL, '1', '2026-11-20 13:37:00', '2026-11-20 13:49:00'),
('9', '9', '2026-11-20 14:31:00', 'Incendio reportado', 'Reporte comunitario', 'Entorno del sector del vivero', '-16.39010000', '-60.94630000', 'Verificada', '0.9000', 'Se registró afectación de vegetación y una estimación de superficie.', '2026-11-20 15:28:00', '1', '2026-11-20 14:40:00', '2026-11-20 15:41:00'),
('10', '10', '2026-11-20 15:34:00', 'Humo', 'Aviso vecinal', 'Camino del sector del sendero', '-16.40350000', '-60.97420000', 'Pendiente', NULL, 'Presencia de humo reportada; pendiente de revisión.', NULL, '1', '2026-11-20 15:43:00', '2026-11-20 15:57:00');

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

CREATE TABLE `inscripcion` (
  `id_inscripcion` int(11) NOT NULL,
  `id_actividad` int(11) NOT NULL,
  `id_voluntario` int(11) NOT NULL,
  `estado` enum('Confirmada','Cancelada','Pendiente') NOT NULL DEFAULT 'Confirmada',
  `asistencia` enum('Pendiente','Asistió','No asistió','Justificado') NOT NULL DEFAULT 'Pendiente',
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `inscripcion` (`id_inscripcion`, `id_actividad`, `id_voluntario`, `estado`, `asistencia`, `fecha_creacion`, `fecha_actualizacion`) VALUES
('1', '1', '1', 'Confirmada', 'Asistió', '2026-11-21 13:02:00', '2026-11-22 10:02:00'),
('2', '1', '3', 'Confirmada', 'Asistió', '2026-11-21 13:08:00', '2026-11-22 10:03:00'),
('3', '3', '4', 'Confirmada', 'No asistió', '2026-11-21 13:14:00', '2026-11-23 15:19:00'),
('4', '3', '5', 'Confirmada', 'Asistió', '2026-11-21 13:20:00', '2026-11-23 15:20:00'),
('5', '6', '6', 'Confirmada', 'Justificado', '2026-11-21 13:26:00', '2026-11-24 11:36:00'),
('6', '6', '7', 'Confirmada', 'Asistió', '2026-11-21 13:32:00', '2026-11-24 11:37:00'),
('7', '9', '8', 'Confirmada', 'Asistió', '2026-11-21 13:38:00', '2026-11-25 16:18:00'),
('8', '9', '1', 'Confirmada', 'Asistió', '2026-11-21 13:44:00', '2026-11-25 16:19:00'),
('9', '2', '3', 'Confirmada', 'Asistió', '2026-11-21 13:50:00', '2026-12-05 10:56:00'),
('10', '2', '4', 'Confirmada', 'No asistió', '2026-11-21 13:56:00', '2026-12-05 10:57:00'),
('11', '7', '5', 'Confirmada', 'Asistió', '2026-11-21 14:02:00', '2026-12-06 15:43:00'),
('12', '5', '6', 'Confirmada', 'Asistió', '2026-11-21 14:08:00', '2026-12-03 09:29:00'),
('13', '2', '7', 'Confirmada', 'Asistió', '2026-11-21 14:14:00', '2026-12-05 11:00:00'),
('14', '7', '8', 'Cancelada', 'Pendiente', '2026-11-21 14:20:00', '2026-11-28 11:17:00'),
('15', '111', '11', 'Confirmada', 'Asistió', '2026-11-27 10:04:00', '2026-11-29 11:00:00'),
('16', '112', '12', 'Confirmada', 'Asistió', '2026-11-27 10:15:00', '2026-12-02 15:30:00'),
('17', '113', '13', 'Confirmada', 'Asistió', '2026-11-27 10:26:00', '2026-12-06 11:49:00'),
('18', '113', '14', 'Confirmada', 'Asistió', '2026-11-27 10:37:00', '2026-12-06 11:50:00'),
('19', '1', '8', 'Confirmada', 'Asistió', '2026-11-21 18:23:00', '2026-11-22 10:10:00'),
('20', '3', '1', 'Confirmada', 'Asistió', '2026-11-22 23:27:00', '2026-11-23 15:26:00'),
('21', '6', '3', 'Confirmada', 'Asistió', '2026-11-23 19:31:00', '2026-11-24 11:42:00'),
('22', '9', '14', 'Confirmada', 'Asistió', '2026-11-25 11:13:00', '2026-11-25 16:23:00'),
('23', '105', '13', 'Confirmada', 'Asistió', '2026-11-25 17:59:00', '2026-11-26 10:34:00'),
('24', '106', '12', 'Confirmada', 'No asistió', '2026-11-26 22:28:00', '2026-11-27 15:15:00'),
('25', '107', '11', 'Confirmada', 'Asistió', '2026-11-27 18:27:00', '2026-11-28 11:26:00'),
('26', '111', '12', 'Confirmada', 'Asistió', '2026-11-28 17:36:00', '2026-11-29 10:47:00'),
('27', '108', '13', 'Confirmada', 'Justificado', '2026-11-28 23:25:00', '2026-11-29 16:48:00'),
('28', '109', '8', 'Confirmada', 'Asistió', '2026-11-29 17:29:00', '2026-11-30 11:04:00'),
('29', '110', '7', 'Confirmada', 'Asistió', '2026-12-01 18:38:00', '2026-12-02 12:25:00'),
('30', '112', '6', 'Confirmada', 'Asistió', '2026-12-01 21:22:00', '2026-12-02 15:21:00'),
('31', '5', '5', 'Confirmada', 'Asistió', '2026-12-02 15:11:00', '2026-12-03 09:22:00'),
('32', '2', '11', 'Confirmada', 'No asistió', '2026-12-04 16:30:00', '2026-12-05 10:53:00'),
('33', '113', '4', 'Confirmada', 'Asistió', '2026-12-05 17:04:00', '2026-12-06 11:39:00'),
('34', '7', '3', 'Confirmada', 'Asistió', '2026-12-05 20:53:00', '2026-12-06 15:40:00'),
('35', '4', '14', 'Confirmada', 'Asistió', '2026-12-06 16:27:00', '2026-12-07 11:26:00'),
('36', '105', '1', 'Confirmada', 'Asistió', '2026-11-25 15:36:00', '2026-11-26 10:47:00'),
('37', '106', '4', 'Confirmada', 'Asistió', '2026-11-26 20:05:00', '2026-11-27 15:28:00'),
('38', '107', '5', 'Confirmada', 'Asistió', '2026-11-27 16:04:00', '2026-11-28 11:39:00'),
('39', '108', '14', 'Confirmada', 'Justificado', '2026-11-28 21:13:00', '2026-11-29 17:00:00'),
('40', '109', '13', 'Confirmada', 'Asistió', '2026-11-29 15:17:00', '2026-11-30 11:16:00'),
('41', '110', '8', 'Confirmada', 'Asistió', '2026-12-01 16:26:00', '2026-12-02 12:37:00'),
('42', '4', '11', 'Confirmada', 'Asistió', '2026-12-06 15:10:00', '2026-12-07 11:33:00'),
('43', '8', '12', 'Confirmada', 'Pendiente', '2026-12-07 14:59:00', '2026-12-07 15:08:00'),
('44', '8', '6', 'Confirmada', 'Pendiente', '2026-12-07 14:48:00', '2026-12-07 14:58:00'),
('45', '8', '7', 'Confirmada', 'Pendiente', '2026-12-07 14:37:00', '2026-12-07 14:48:00'),
('46', '114', '7', 'Confirmada', 'Pendiente', '2026-12-07 14:26:00', '2026-12-07 14:38:00'),
('47', '114', '6', 'Confirmada', 'Pendiente', '2026-12-07 14:15:00', '2026-12-07 14:28:00'),
('48', '114', '5', 'Confirmada', 'Pendiente', '2026-12-07 14:04:00', '2026-12-07 14:18:00');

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

INSERT INTO `solicitud` (`id_solicitud`, `id_voluntario`, `id_usuario_revisor`, `motivo`, `estado`, `fecha_resolucion`, `fecha_creacion`, `fecha_actualizacion`) VALUES
('1', '1', '1', 'Apoyar las capacitaciones de prevención.', 'Aprobada', '2026-11-20 09:04:00', '2026-11-19 10:01:00', '2026-11-20 09:06:00'),
('2', '2', NULL, 'Participar en las capacitaciones de mi zona.', 'Pendiente', NULL, '2026-11-19 10:09:00', '2026-11-19 10:15:00'),
('3', '3', '1', 'Colaborar en el registro de asistencia.', 'Aprobada', '2026-11-20 09:22:00', '2026-11-19 10:17:00', '2026-11-20 09:24:00'),
('4', '4', '1', 'Aprender sobre el cuidado del bosque.', 'Aprobada', '2026-11-20 09:31:00', '2026-11-19 10:25:00', '2026-11-20 09:33:00'),
('5', '5', '1', 'Ayudar a organizar los materiales.', 'Aprobada', '2026-11-20 09:40:00', '2026-11-19 10:33:00', '2026-11-20 09:42:00'),
('6', '6', '1', 'Conocer los canales de aviso.', 'Aprobada', '2026-11-20 09:49:00', '2026-11-19 10:41:00', '2026-11-20 09:51:00'),
('7', '7', '1', 'Apoyar al equipo de capacitación.', 'Aprobada', '2026-11-20 09:58:00', '2026-11-19 10:49:00', '2026-11-20 10:00:00'),
('8', '8', '1', 'Colaborar en la difusión comunitaria.', 'Aprobada', '2026-11-20 10:07:00', '2026-11-19 10:57:00', '2026-11-20 10:09:00'),
('9', '9', NULL, 'Colaborar con el registro de actividades comunitarias.', 'Pendiente', NULL, '2026-11-19 11:05:00', '2026-11-19 11:11:00'),
('10', '10', '1', 'Aprender a consultar los avisos de mi zona.', 'Rechazada', '2026-11-20 10:25:00', '2026-11-19 11:13:00', '2026-11-20 10:27:00'),
('11', '11', '1', 'Apoyar la educación ambiental.', 'Aprobada', '2026-11-25 10:01:00', '2026-11-24 10:02:00', '2026-11-25 10:03:00'),
('12', '12', '1', 'Colaborar con el registro comunitario.', 'Aprobada', '2026-11-25 10:08:00', '2026-11-24 10:09:00', '2026-11-25 10:10:00'),
('13', '13', '1', 'Participar en jornadas de formación.', 'Aprobada', '2026-11-25 10:15:00', '2026-11-24 10:16:00', '2026-11-25 10:17:00'),
('14', '14', '1', 'Apoyar la organización de materiales.', 'Aprobada', '2026-11-25 10:22:00', '2026-11-24 10:23:00', '2026-11-25 10:24:00'),
('15', '15', NULL, 'Conocer las actividades del voluntariado.', 'Pendiente', NULL, '2026-11-24 10:30:00', '2026-11-24 10:35:00');

CREATE TABLE `usuario` (
  `id_usuario` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `apellido_paterno` varchar(30) NOT NULL,
  `apellido_materno` varchar(30) DEFAULT NULL,
  `genero` enum('Masculino','Femenino','Otro') NOT NULL,
  `correo` varchar(120) NOT NULL,
  `correo_alterno` varchar(120) DEFAULT NULL,
  `password_hash` varchar(255) NOT NULL,
  `rol` enum('Superadmin','Admin','Voluntario','Usuario','Coordinador') NOT NULL DEFAULT 'Voluntario',
  `activo` tinyint(4) NOT NULL DEFAULT 1,
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `usuario` (`id_usuario`, `nombre`, `apellido_paterno`, `apellido_materno`, `genero`, `correo`, `password_hash`, `rol`, `activo`, `fecha_creacion`, `fecha_actualizacion`) VALUES
('1', 'Rousse', 'Ferreira', 'Araujo', 'Femenino', 'rousse.ferreira@voltria.eco.bo', '$2b$12$MfnDuHrA5azQKka7B.1WNOfLAi/.rzg6uIvnarjuUfoj4hBCHOQg2', 'Admin', '1', '2026-11-18 08:03:00', '2026-11-18 09:12:00'),
('2', 'Ana', 'Rojas', 'Vera', 'Femenino', 'ana.rojas@voltria.eco.bo', '$2b$12$KIxEb4syAy/4rVagltPArOeP8sf8E0Bhqk65hKY/MllXwUYRCw6ju', 'Voluntario', '1', '2026-11-18 08:10:00', '2026-11-20 09:08:00'),
('3', 'Leo', 'Luna', 'Ríos', 'Masculino', 'luna.r.leo@gmail.com', '$2b$12$p0bNGt/L9vyL90nxE917weLXSj0yHVpFYGRgIlZ94FQie//3r2tXa', 'Usuario', '1', '2026-11-18 08:17:00', '2026-11-18 09:18:00'),
('4', 'Elena', 'Ruiz', 'Paz', 'Femenino', 'elena.ruiz@voltria.eco.bo', '$2b$12$XQuIYVbpDDqEtX6TByZF1.RUIx0eye3eY8d5dmTQPDe.j0s7M64V2', 'Voluntario', '1', '2026-11-18 08:24:00', '2026-11-20 09:26:00'),
('5', 'Mateo', 'Prado', 'Lara', 'Masculino', 'mateo.prado@voltria.eco.bo', '$2b$12$nmMOHvM/A6iX.pl0PrAAYuJufb6MvHu8h18r1Hep7U9cI.PqSQ.Fm', 'Voluntario', '1', '2026-11-18 08:31:00', '2026-11-20 09:35:00'),
('6', 'Nora', 'Molina', 'Cano', 'Femenino', 'nora.molina@voltria.eco.bo', '$2b$12$iCVGVMoAzcGfpbVVAbF0k.tTSz7nBq0AVkyrvucIGmW2H16OKMNdq', 'Voluntario', '1', '2026-11-18 08:38:00', '2026-11-20 09:44:00'),
('7', 'Simón', 'Vega', 'Díaz', 'Masculino', 'simon.vega@voltria.eco.bo', '$2b$12$HRJSdvYExkNVV.SZyptFFuXDOnI0lJNzhyuOA05E3DCg.bE6ShSj2', 'Voluntario', '1', '2026-11-18 08:45:00', '2026-11-20 09:53:00'),
('8', 'Lina', 'Soto', 'Peña', 'Femenino', 'lina.soto@voltria.eco.bo', '$2b$12$4y3tK1Annwp79PIhCefDDuA37XoCVAqlWj1SAeNtskc08rZo.L9y2', 'Voluntario', '1', '2026-11-18 08:52:00', '2026-11-20 10:02:00'),
('9', 'Bruno', 'Leal', 'Mesa', 'Masculino', 'bruno.leal@voltria.eco.bo', '$2b$12$DP9kLFR8iF0rfGYxSrqxQ.wH32Wj7tlbKL0W5owhMBoYCTO1G2pG6', 'Voluntario', '1', '2026-11-18 08:59:00', '2026-11-20 10:11:00'),
('10', 'Inés', 'Roca', 'Siles', 'Femenino', 'roca.s.ines@gmail.com', '$2b$12$BnltRdRWDFSchMtbscUILuUUXWJwxMQd3lm8PAan/hmCYHoBbtRYe', 'Usuario', '1', '2026-11-18 09:06:00', '2026-11-18 09:39:00'),
('11', 'Joel', 'Silva', 'Rey', 'Masculino', 'silva.r.joel@gmail.com', '$2b$12$xhSBqs1g/bYJ47iFQk9uwenYkFo5gT8zBQqkvQD/qL7iuJ0E16fTO', 'Usuario', '1', '2026-11-18 09:13:00', '2026-11-20 10:29:00'),
('12', 'Mara', 'Solís', 'Cruz', 'Femenino', 'solis.c.mara@gmail.com', '$2b$12$cIMgzTDLvlZmcw9neyJ.mOpdmXK/WA/Gb1kvb5Xk88o1laSsw.WWu', 'Usuario', '1', '2026-11-18 09:20:00', '2026-11-18 09:45:00'),
('13', 'Alex', 'Cortez', NULL, 'Otro', 'alex.cortez@voltria.eco.bo', '$2b$12$ODWVifwrCX9HzIano5uyAOKcF4UBPKoAT6SP7xcQ5ciwi5PaUjDLy', 'Coordinador', '1', '2026-11-18 09:27:00', '2026-11-18 09:48:00'),
('14', 'Camila', 'Méndez', 'López', 'Femenino', 'camila.mendez@voltria.eco.bo', '$2b$12$DyAKcrm7qLm1u/q5GjE6dOoALrgdHxWJKfyxuzyqpns/mHpMQilIi', 'Voluntario', '1', '2026-11-22 08:07:00', '2026-11-25 15:05:00'),
('15', 'Diego', 'Flores', 'Ríos', 'Masculino', 'diego.flores@voltria.eco.bo', '$2b$12$hKtOiaZH0GZJ0RFFtMc8Q./W61zLywOMCVQ.gYjAH.V/xAPHenkpa', 'Voluntario', '1', '2026-11-22 09:10:00', '2026-11-25 15:09:00'),
('16', 'Lucía', 'Vargas', 'Paz', 'Femenino', 'lucia.vargas@voltria.eco.bo', '$2b$12$0J6TFKsZ2M0buXxlhiROkOh4ove3UyU2HZ5Uzrz3oCNlAy8ULbGlS', 'Voluntario', '1', '2026-11-22 10:13:00', '2026-11-25 15:13:00'),
('17', 'Gabriel', 'Ortiz', 'Cano', 'Masculino', 'gabriel.ortiz@voltria.eco.bo', '$2b$12$qyo4i0s3zn.aYkMr5hKsFu33B93SxqqzeDcUcElvQAqPZNwV3F6va', 'Voluntario', '1', '2026-11-23 08:16:00', '2026-11-25 15:17:00'),
('18', 'Sofía', 'Paredes', 'Vera', 'Femenino', 'paredes.v.sofia@gmail.com', '$2b$12$j2peSbfLefTNMFGQco0DP.pbhdvOxYDtDU4cTVzqif8zwFzUjgMsW', 'Usuario', '1', '2026-11-23 09:19:00', '2026-11-24 15:21:00'),
('19', 'Daniel', 'Rivera', 'Solís', 'Masculino', 'rivera.s.daniel@gmail.com', '$2b$12$m/lGijktbTKL2M.3R01esu0cUesr3i1OJzmW9BwMuJ60DJUReEAMe', 'Usuario', '1', '2026-11-23 10:22:00', '2026-11-24 15:25:00'),
('20', 'Valeria', 'Suárez', 'Mora', 'Femenino', 'suarez.m.valeria@gmail.com', '$2b$12$6ibMHeftLkpVL9FGosnw8eA2IPCjE0V6IiyHBPNvgSJXgIjukiWNS', 'Usuario', '1', '2026-11-24 08:25:00', '2026-11-24 15:29:00'),
('21', 'Marco', 'Aguilar', 'León', 'Masculino', 'marco.aguilar@voltria.eco.bo', '$2b$12$pRP.dG9gD1hvmwzy4x9gV.cDYQbWJBfowNPJy8CBJfkCnZRkTRguG', 'Coordinador', '1', '2026-11-24 09:28:00', '2026-11-24 15:33:00');

INSERT INTO `usuario` (`id_usuario`, `nombre`, `apellido_paterno`, `apellido_materno`, `genero`, `correo`, `password_hash`, `rol`, `activo`) VALUES
('108', 'Carlos Ignacio', 'Valdivia', 'Huarachi', 'Masculino', 'ignacio.valdivia@voltria.eco.bo', '$2y$12$dbKjWc4Gvrk4ZQyQtQ0yzuOXT.qMk27ech0JlWxl9GV.NoE46Zkmy', 'Admin', 1);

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

INSERT INTO `voluntario` (`id_voluntario`, `id_usuario`, `fecha_nacimiento`, `carnet_identidad`, `disponibilidad`, `telefono`, `activo`, `fecha_creacion`, `fecha_actualizacion`) VALUES
('1', '2', '1996-05-04', '13349835', 'Sábados por la mañana', '71265019', '1', '2026-11-19 08:05:00', '2026-11-20 09:07:00'),
('2', '3', '1997-05-05', '14826591', 'Viernes por la tarde', '71265038', '0', '2026-11-19 08:12:00', '2026-11-19 08:15:00'),
('3', '4', '1998-05-06', '12574103', 'Entre semana', '71265057', '1', '2026-11-19 08:19:00', '2026-11-20 09:25:00'),
('4', '5', '1999-05-07', '13683072', 'Domingos', '71265076', '1', '2026-11-19 08:26:00', '2026-11-20 09:34:00'),
('5', '6', '2000-05-08', '14297618', 'Lunes y miércoles', '71265095', '1', '2026-11-19 08:33:00', '2026-11-20 09:43:00'),
('6', '7', '2001-05-09', '15820463', 'Sábados por la mañana', '71265114', '1', '2026-11-19 08:40:00', '2026-11-20 09:52:00'),
('7', '8', '2002-05-10', '12935648', 'Viernes por la tarde', '71265133', '1', '2026-11-19 08:47:00', '2026-11-20 10:01:00'),
('8', '9', '2003-05-11', '14480927', 'Entre semana', '71265152', '1', '2026-11-19 08:54:00', '2026-11-20 10:10:00'),
('9', '10', '2004-05-12', '13751904', 'Domingos', '71265171', '0', '2026-11-19 09:01:00', '2026-11-19 09:04:00'),
('10', '11', '2005-05-13', '15067382', 'Lunes y miércoles', '71265190', '0', '2026-11-19 09:08:00', '2026-11-20 10:28:00'),
('11', '14', '1994-02-11', '90010000', 'Fines de semana', '70009000', '1', '2026-11-24 09:02:00', '2026-11-25 10:04:00'),
('12', '15', '1995-03-12', '90010001', 'Por las mañanas', '70009001', '1', '2026-11-24 09:09:00', '2026-11-25 10:11:00'),
('13', '16', '1996-04-13', '90010002', 'Entre semana', '70009002', '1', '2026-11-24 09:16:00', '2026-11-25 10:18:00'),
('14', '17', '1997-05-14', '90010003', 'Por las tardes', '70009003', '1', '2026-11-24 09:23:00', '2026-11-25 10:25:00'),
('15', '18', '1998-06-15', '90010004', 'Sábados', '70009004', '0', '2026-11-24 09:30:00', '2026-11-24 10:37:00');

CREATE TABLE `zona` (
  `id_zona` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `departamento` enum('BN','CB','CH','LP','OR','PD','PT','SC','TJ') NOT NULL DEFAULT 'SC',
  `municipio` varchar(60) NOT NULL DEFAULT 'San Ignacio de Velasco',
  `activo` tinyint(4) NOT NULL DEFAULT 1,
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `zona` (`id_zona`, `nombre`, `departamento`, `municipio`, `activo`, `fecha_creacion`, `fecha_actualizacion`) VALUES
('1', 'Zona urbana', 'SC', 'San Ignacio de Velasco', '1', '2026-11-18 10:02:00', '2026-11-18 12:01:00'),
('2', 'Zona norte', 'SC', 'San Ignacio de Velasco', '1', '2026-11-18 10:10:00', '2026-11-18 12:05:00'),
('3', 'Zona rural sur', 'SC', 'San Ignacio de Velasco', '1', '2026-11-18 10:18:00', '2026-11-18 12:09:00'),
('4', 'Sector este', 'SC', 'San Ignacio de Velasco', '1', '2026-11-18 10:26:00', '2026-11-18 12:13:00'),
('5', 'Sector oeste', 'SC', 'San Ignacio de Velasco', '1', '2026-11-18 10:34:00', '2026-11-18 12:17:00'),
('6', 'Sector ribereño', 'SC', 'San Ignacio de Velasco', '1', '2026-11-18 10:42:00', '2026-11-18 12:21:00'),
('7', 'Sector del mirador', 'SC', 'San Ignacio de Velasco', '1', '2026-11-18 10:50:00', '2026-11-18 12:25:00'),
('8', 'Sector de la laguna', 'SC', 'San Ignacio de Velasco', '1', '2026-11-18 10:58:00', '2026-11-18 12:29:00'),
('9', 'Sector del vivero', 'SC', 'San Ignacio de Velasco', '1', '2026-11-18 11:06:00', '2026-11-18 12:33:00'),
('10', 'Sector del sendero', 'SC', 'San Ignacio de Velasco', '1', '2026-11-18 11:14:00', '2026-11-18 12:37:00');

ALTER TABLE `actividad`
  ADD PRIMARY KEY (`id_actividad`),
  ADD KEY `fk_actividad_zona` (`id_zona`),
  ADD KEY `fk_actividad_alerta` (`id_alerta`);

ALTER TABLE `alerta`
  ADD PRIMARY KEY (`id_alerta`),
  ADD KEY `fk_alerta_zona` (`id_zona`);

ALTER TABLE `bitacora`
  ADD PRIMARY KEY (`id_bitacora`),
  ADD KEY `fk_bitacora_usuario_idx` (`id_usuario`);

ALTER TABLE `inscripcion`
  ADD PRIMARY KEY (`id_inscripcion`),
  ADD UNIQUE KEY `uq_inscripcion_actividad_voluntario` (`id_actividad`,`id_voluntario`),
  ADD KEY `fk_inscripcion_voluntario` (`id_voluntario`);

ALTER TABLE `solicitud`
  ADD PRIMARY KEY (`id_solicitud`),
  ADD KEY `fk_solicitud_voluntario` (`id_voluntario`),
  ADD KEY `fk_solicitud_usuario_revisor` (`id_usuario_revisor`);

ALTER TABLE `usuario`
  ADD PRIMARY KEY (`id_usuario`),
  ADD UNIQUE KEY `uq_usuario_correo` (`correo`),
  ADD UNIQUE KEY `uq_usuario_correo_alterno` (`correo_alterno`),
  ADD CONSTRAINT `chk_usuario_dominio_rol` CHECK (
    (`rol` = 'Usuario' AND LOWER(`correo`) LIKE '%@gmail.com' AND `correo_alterno` IS NULL)
    OR (`rol` <> 'Usuario' AND LOWER(`correo`) LIKE '%@voltria.eco.bo')
  );

ALTER TABLE `voluntario`
  ADD PRIMARY KEY (`id_voluntario`),
  ADD UNIQUE KEY `uq_voluntario_usuario` (`id_usuario`),
  ADD UNIQUE KEY `uq_voluntario_carnet_identidad` (`carnet_identidad`),
  ADD UNIQUE KEY `uq_voluntario_telefono` (`telefono`);

ALTER TABLE `zona`
  ADD PRIMARY KEY (`id_zona`),
  ADD UNIQUE KEY `uq_zona_nombre` (`municipio`,`nombre`);

ALTER TABLE `actividad`
  MODIFY `id_actividad` int(11) NOT NULL AUTO_INCREMENT;

ALTER TABLE `alerta`
  MODIFY `id_alerta` int(11) NOT NULL AUTO_INCREMENT;

ALTER TABLE `bitacora`
  MODIFY `id_bitacora` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=1;

ALTER TABLE `inscripcion`
  MODIFY `id_inscripcion` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=49;

ALTER TABLE `solicitud`
  MODIFY `id_solicitud` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

ALTER TABLE `usuario`
  MODIFY `id_usuario` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=109;

ALTER TABLE `voluntario`
  MODIFY `id_voluntario` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=108;

ALTER TABLE `zona`
  MODIFY `id_zona` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

CREATE SQL SECURITY INVOKER VIEW `v_bitacora_lectura` AS
SELECT b.id_bitacora, b.fecha_creacion, b.id_usuario,
 COALESCE(b.actor_nombre, NULLIF(CONCAT_WS(' ',u.nombre,u.apellido_paterno,u.apellido_materno),''), CONCAT('Cuenta histórica #',b.id_usuario),'Sin actor documentado') AS quien,
 COALESCE(b.actor_rol,IF(u.rol IS NULL,NULL,CONCAT(u.rol,' (actual)')),'Sin rol documentado') AS rol,
 COALESCE(b.origen,IF(u.id_usuario IS NULL,'Histórico','Histórico · identidad actual')) AS origen,
 b.tabla_afectada,b.id_registro,b.accion,
 CASE b.accion WHEN 'INSERT' THEN 'Creación' WHEN 'UPDATE' THEN 'Modificación' WHEN 'DELETE' THEN 'Eliminación' WHEN 'INICIO_SESION' THEN 'Inicio de sesión' WHEN 'CIERRE_SESION' THEN 'Cierre de sesión' WHEN 'CONSULTA' THEN 'Consulta' ELSE b.accion END AS operacion,
 b.detalle
FROM bitacora b LEFT JOIN usuario u ON u.id_usuario=b.id_usuario;

ALTER TABLE `actividad`
  ADD CONSTRAINT `fk_actividad_alerta` FOREIGN KEY (`id_alerta`) REFERENCES `alerta` (`id_alerta`),
  ADD CONSTRAINT `fk_actividad_zona` FOREIGN KEY (`id_zona`) REFERENCES `zona` (`id_zona`);

ALTER TABLE `alerta`
  ADD CONSTRAINT `fk_alerta_zona` FOREIGN KEY (`id_zona`) REFERENCES `zona` (`id_zona`);

ALTER TABLE `bitacora`
  ADD CONSTRAINT `fk_bitacora_usuario` FOREIGN KEY (`id_usuario`) REFERENCES `usuario` (`id_usuario`) ON DELETE SET NULL ON UPDATE CASCADE;

ALTER TABLE `inscripcion`
  ADD CONSTRAINT `fk_inscripcion_actividad` FOREIGN KEY (`id_actividad`) REFERENCES `actividad` (`id_actividad`),
  ADD CONSTRAINT `fk_inscripcion_voluntario` FOREIGN KEY (`id_voluntario`) REFERENCES `voluntario` (`id_voluntario`);

ALTER TABLE `solicitud`
  ADD CONSTRAINT `fk_solicitud_usuario_revisor` FOREIGN KEY (`id_usuario_revisor`) REFERENCES `usuario` (`id_usuario`),
  ADD CONSTRAINT `fk_solicitud_voluntario` FOREIGN KEY (`id_voluntario`) REFERENCES `voluntario` (`id_voluntario`);

ALTER TABLE `voluntario`
  ADD CONSTRAINT `fk_voluntario_usuario` FOREIGN KEY (`id_usuario`) REFERENCES `usuario` (`id_usuario`);
CREATE TABLE `sala` (
 `id_sala` INT NOT NULL AUTO_INCREMENT,
 `id_zona` INT NOT NULL,
 `nombre` VARCHAR(100) NOT NULL,
 `capacidad` INT NOT NULL CHECK (`capacidad` > 0),
 `direccion` VARCHAR(150) DEFAULT NULL,
 `latitud` DECIMAL(10,8) DEFAULT NULL,
 `longitud` DECIMAL(11,8) DEFAULT NULL,
 `activo` TINYINT NOT NULL DEFAULT 1,
 `fecha_creacion` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
 `fecha_actualizacion` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
 PRIMARY KEY (`id_sala`),
 UNIQUE KEY `uq_sala_zona_nombre` (`id_zona`,`nombre`),
 UNIQUE KEY `uq_sala_id_zona` (`id_sala`,`id_zona`),
 CONSTRAINT `fk_sala_zona` FOREIGN KEY (`id_zona`) REFERENCES `zona` (`id_zona`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `sala` (`id_sala`, `id_zona`, `nombre`, `capacidad`, `direccion`, `latitud`, `longitud`, `activo`, `fecha_creacion`, `fecha_actualizacion`) VALUES
('1', '1', 'Sala 1', '25', 'Zona urbana, salón principal', '-16.37980000', '-60.96730000', '1', '2026-11-19 15:03:00', '2026-11-20 08:02:00'),
('2', '2', 'Sala 2', '25', 'Zona norte, acceso principal', '-16.36870000', '-60.96410000', '1', '2026-11-19 15:06:00', '2026-11-20 08:04:00'),
('3', '3', 'Sala 3', '25', 'Zona rural sur, área de reuniones', '-16.38810000', '-60.96170000', '1', '2026-11-19 15:09:00', '2026-11-20 08:06:00'),
('4', '4', 'Sala 4', '25', 'Sector este, bloque de formación', '-16.37640000', '-60.95320000', '1', '2026-11-19 15:12:00', '2026-11-20 08:08:00'),
('5', '5', 'Sala 5', '25', 'Sector oeste, salón de reuniones', '-16.38120000', '-60.97480000', '1', '2026-11-19 15:15:00', '2026-11-20 08:10:00'),
('6', '6', 'Sala 6', '25', 'Sector ribereño, acceso al salón', '-16.39240000', '-60.97020000', '1', '2026-11-19 15:18:00', '2026-11-20 08:12:00'),
('7', '7', 'Sala 7', '25', 'Sector del mirador, área de capacitación', '-16.36590000', '-60.95380000', '1', '2026-11-19 15:21:00', '2026-11-20 08:14:00'),
('8', '8', 'Sala 8', '25', 'Sector de la laguna, salón principal', '-16.37210000', '-60.97540000', '1', '2026-11-19 15:24:00', '2026-11-20 08:16:00'),
('9', '9', 'Sala 9', '25', 'Sector del vivero, área educativa', '-16.38440000', '-60.95630000', '1', '2026-11-19 15:27:00', '2026-11-20 08:18:00'),
('10', '10', 'Sala 10', '25', 'Sector del sendero, punto de encuentro', '-16.39060000', '-60.97910000', '1', '2026-11-19 15:30:00', '2026-11-20 08:20:00'),
('11', '1', 'Aula comunitaria', '25', 'Zona urbana, aula comunitaria', '-16.37530000', '-60.96960000', '1', '2026-11-19 15:33:00', '2026-11-20 08:22:00'),
('12', '2', 'Aula comunitaria', '25', 'Zona norte, aula comunitaria', '-16.36650000', '-60.96190000', '1', '2026-11-19 15:36:00', '2026-11-20 08:24:00'),
('13', '3', 'Aula comunitaria', '25', 'Zona rural sur, aula comunitaria', '-16.38660000', '-60.96540000', '1', '2026-11-19 15:39:00', '2026-11-20 08:26:00'),
('14', '1', 'Sala educativa central', '20', 'Zona urbana, bloque educativo central', '-16.37380000', '-60.96470000', '1', '2026-11-25 08:11:00', '2026-11-25 09:08:00'),
('15', '2', 'Aula de formación norte', '24', 'Zona norte, aula de formación', '-16.36920000', '-60.97090000', '1', '2026-11-25 08:20:00', '2026-11-25 09:13:00'),
('16', '4', 'Salón de encuentro este', '18', 'Sector este, salón de encuentro', '-16.38290000', '-60.95380000', '1', '2026-11-25 08:29:00', '2026-11-25 09:18:00'),
('17', '6', 'Espacio de coordinación ribereño', '16', 'Sector ribereño, espacio de coordinación', '-16.39410000', '-60.96340000', '1', '2026-11-25 08:38:00', '2026-11-25 09:23:00');
ALTER TABLE `actividad` ADD KEY `idx_actividad_sala_fecha` (`id_sala`,`fecha_actividad`),
 ADD CONSTRAINT `fk_actividad_sala_zona` FOREIGN KEY (`id_sala`,`id_zona`) REFERENCES `sala` (`id_sala`,`id_zona`);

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
    IF(OLD.id_sala <=> NEW.id_sala, '', CONCAT(' · sala ID: ',COALESCE(CAST(OLD.id_sala AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.id_sala AS CHAR), 'sin valor'))),
    IF(OLD.cupo <=> NEW.cupo, '', CONCAT(' · cupo: ',COALESCE(CAST(OLD.cupo AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.cupo AS CHAR), 'sin valor'))),
    IF(OLD.estado <=> NEW.estado, '', CONCAT(' · estado: ',COALESCE(CAST(OLD.estado AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.estado AS CHAR), 'sin valor'))),
    IF(OLD.nombre <=> NEW.nombre, '', CONCAT(' · nombre: ',COALESCE(CAST(OLD.nombre AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.nombre AS CHAR), 'sin valor'))),
    IF(OLD.latitud <=> NEW.latitud AND OLD.longitud <=> NEW.longitud, '',
       CONCAT(' · punto de encuentro: ',COALESCE(CONCAT(OLD.latitud, ', ', OLD.longitud),'sin registrar'),
              ' → ',COALESCE(CONCAT(NEW.latitud, ', ', NEW.longitud),'sin registrar')))))
$$
DELIMITER ;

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

DELIMITER $$
CREATE TRIGGER `trg_sala_insert` AFTER INSERT ON `sala` FOR EACH ROW
 INSERT INTO bitacora (id_usuario,tabla_afectada,id_registro,accion,detalle)
 VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual),'sala',NEW.id_sala,'INSERT',CONCAT('Creó sala #',NEW.id_sala,' · ',NEW.nombre,' · capacidad: ',NEW.capacidad))$$
CREATE TRIGGER `trg_sala_update` AFTER UPDATE ON `sala` FOR EACH ROW
 INSERT INTO bitacora (id_usuario,tabla_afectada,id_registro,accion,detalle)
 VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual),'sala',NEW.id_sala,'UPDATE',CONCAT('Actualizó sala #',NEW.id_sala,' · ',NEW.nombre,' · capacidad: ',OLD.capacidad,' → ',NEW.capacidad,' · activo: ',NEW.activo))$$
CREATE TRIGGER `trg_sala_delete` AFTER DELETE ON `sala` FOR EACH ROW
 INSERT INTO bitacora (id_usuario,tabla_afectada,id_registro,accion,detalle)
 VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual),'sala',OLD.id_sala,'DELETE',CONCAT('Eliminó sala #',OLD.id_sala,' · ',OLD.nombre))$$
DELIMITER ;

COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

SELECT id_usuario, nombre, apellido_paterno, apellido_materno, correo, rol, activo FROM usuario WHERE rol='Admin';

SET NAMES utf8mb4;
USE voltria_mvc;
DROP PROCEDURE IF EXISTS migrar_inscripciones_voltria;
DELIMITER $$
CREATE PROCEDURE migrar_inscripciones_voltria()
BEGIN
    IF NOT EXISTS (SELECT 1 FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME='usuario' AND COLUMN_NAME='carnet_identidad') THEN
        ALTER TABLE usuario ADD COLUMN carnet_identidad VARCHAR(25) NULL,
            ADD UNIQUE KEY uq_usuario_carnet_identidad (carnet_identidad);
    END IF;
    IF NOT EXISTS (SELECT 1 FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME='inscripcion' AND COLUMN_NAME='id_usuario') THEN
        ALTER TABLE inscripcion ADD COLUMN id_usuario INT NULL;
    END IF;

    IF EXISTS (SELECT 1 FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME='voluntario' AND COLUMN_NAME='carnet_identidad') THEN
        UPDATE usuario u JOIN voluntario v USING (id_usuario)
           SET u.carnet_identidad=v.carnet_identidad, u.fecha_actualizacion=u.fecha_actualizacion
         WHERE u.carnet_identidad IS NULL;
        IF EXISTS (SELECT 1 FROM voluntario v LEFT JOIN usuario u USING(id_usuario)
                   WHERE u.id_usuario IS NULL OR NOT (u.carnet_identidad <=> v.carnet_identidad)) THEN
            SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT='Revisa los carnets de las cuentas antes de continuar.';
        END IF;
    END IF;

    IF EXISTS (SELECT 1 FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME='inscripcion' AND COLUMN_NAME='id_voluntario') THEN
        UPDATE inscripcion i JOIN voluntario v USING(id_voluntario)
           SET i.id_usuario=v.id_usuario, i.fecha_actualizacion=i.fecha_actualizacion
         WHERE i.id_usuario IS NULL;
        IF EXISTS (SELECT 1 FROM inscripcion i LEFT JOIN voluntario v USING (id_voluntario)
                   WHERE v.id_usuario IS NULL OR NOT (i.id_usuario <=> v.id_usuario)) THEN
            SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT='Hay inscripciones sin una cuenta coincidente.';
        END IF;
        DROP TRIGGER IF EXISTS trg_inscripcion_delete;
        DROP TRIGGER IF EXISTS trg_inscripcion_insert;
        DROP TRIGGER IF EXISTS trg_inscripcion_update;
        ALTER TABLE inscripcion DROP FOREIGN KEY fk_inscripcion_voluntario,
            ADD UNIQUE KEY uq_inscripcion_actividad_usuario (id_actividad,id_usuario),
            MODIFY id_usuario INT NOT NULL,
            ADD CONSTRAINT fk_inscripcion_usuario FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario),
            DROP INDEX uq_inscripcion_actividad_voluntario,
            DROP COLUMN id_voluntario;
    END IF;
    IF EXISTS (SELECT 1 FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME='voluntario' AND COLUMN_NAME='carnet_identidad') THEN
        DROP TRIGGER IF EXISTS trg_voluntario_update;
        ALTER TABLE voluntario DROP COLUMN carnet_identidad;
    END IF;
END$$
DELIMITER ;
CALL migrar_inscripciones_voltria();
DROP PROCEDURE migrar_inscripciones_voltria;

DROP TRIGGER IF EXISTS trg_inscripcion_delete;
DELIMITER $$
CREATE TRIGGER `trg_inscripcion_delete` AFTER DELETE ON `inscripcion` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'inscripcion', OLD.id_inscripcion, 'DELETE', CONCAT(
    'Eliminó inscripción #',
    OLD.id_inscripcion,
    ' · participante #',
    OLD.id_usuario,
    ' · capacitación #',
    OLD.id_actividad,
    ' · estado: ',
    COALESCE(CAST(OLD.estado AS CHAR), 'sin valor'),
    ' · asistencia: ',
    COALESCE(CAST(OLD.asistencia AS CHAR), 'sin valor')))
$$
DELIMITER ;

DROP TRIGGER IF EXISTS trg_inscripcion_insert;
DELIMITER $$
CREATE TRIGGER `trg_inscripcion_insert` AFTER INSERT ON `inscripcion` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'inscripcion', NEW.id_inscripcion, 'INSERT', CONCAT(
    'Creó inscripción #',
    NEW.id_inscripcion,
    ' · participante #',
    NEW.id_usuario,
    ' · capacitación #',
    NEW.id_actividad,
    ' · estado: ',
    COALESCE(CAST(NEW.estado AS CHAR), 'sin valor'),
    ' · asistencia: ',
    COALESCE(CAST(NEW.asistencia AS CHAR), 'sin valor')))
$$
DELIMITER ;

DROP TRIGGER IF EXISTS trg_inscripcion_update;
DELIMITER $$
CREATE TRIGGER `trg_inscripcion_update` AFTER UPDATE ON `inscripcion` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'inscripcion', NEW.id_inscripcion, 'UPDATE', CONCAT(
    'Actualizó inscripción #',
    NEW.id_inscripcion,
    ' · participante #',
    NEW.id_usuario,
    ' · capacitación #',
    NEW.id_actividad,
    IF(OLD.id_actividad <=> NEW.id_actividad, '', CONCAT(' · capacitación: ',COALESCE(CAST(OLD.id_actividad AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.id_actividad AS CHAR), 'sin valor'))),
    IF(OLD.id_usuario <=> NEW.id_usuario, '', CONCAT(' · participante: ',COALESCE(CAST(OLD.id_usuario AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.id_usuario AS CHAR), 'sin valor'))),
    IF(OLD.estado <=> NEW.estado, '', CONCAT(' · estado: ',COALESCE(CAST(OLD.estado AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.estado AS CHAR), 'sin valor'))),
    IF(OLD.asistencia <=> NEW.asistencia, '', CONCAT(' · asistencia: ',COALESCE(CAST(OLD.asistencia AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.asistencia AS CHAR), 'sin valor')))))
$$
DELIMITER ;

DROP TRIGGER IF EXISTS trg_voluntario_update;
DELIMITER $$
CREATE TRIGGER `trg_voluntario_update` AFTER UPDATE ON `voluntario` FOR EACH ROW INSERT INTO bitacora (id_usuario, tabla_afectada, id_registro, accion, detalle)
  VALUES ((SELECT id_usuario FROM usuario WHERE id_usuario=@usuario_actual), 'voluntario', NEW.id_voluntario, 'UPDATE', CONCAT(
    'Actualizó perfil de voluntariado #',
    NEW.id_voluntario,
    IF(OLD.id_usuario <=> NEW.id_usuario, '', CONCAT(' · cuenta: ',COALESCE(CAST(OLD.id_usuario AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.id_usuario AS CHAR), 'sin valor'))),
    IF(OLD.fecha_nacimiento <=> NEW.fecha_nacimiento, '', ' · fecha nacimiento actualizada/o'),
    IF(OLD.disponibilidad <=> NEW.disponibilidad, '', CONCAT(' · disponibilidad: ',COALESCE(CAST(OLD.disponibilidad AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.disponibilidad AS CHAR), 'sin valor'))),
    IF(OLD.telefono <=> NEW.telefono, '', ' · telefono actualizada/o'),
    IF(OLD.activo <=> NEW.activo, '', CONCAT(' · habilitación: ',IF(OLD.activo=1,'Activo','Inactivo'),' → ',IF(NEW.activo=1,'Activo','Inactivo')))))
$$
DELIMITER ;

DROP TRIGGER IF EXISTS trg_usuario_update;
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
    IF(OLD.carnet_identidad <=> NEW.carnet_identidad, '', ' · carnet actualizada/o'),
    IF(OLD.correo <=> NEW.correo, '', ' · correo actualizada/o'),
    IF(OLD.password_hash <=> NEW.password_hash, '', ' · credencial actualizada/o'),
    IF(OLD.rol <=> NEW.rol, '', CONCAT(' · rol: ',COALESCE(CAST(OLD.rol AS CHAR), 'sin valor'),' → ',COALESCE(CAST(NEW.rol AS CHAR), 'sin valor'))),
    IF(OLD.activo <=> NEW.activo, '', CONCAT(' · habilitación: ',IF(OLD.activo=1,'Activo','Inactivo'),' → ',IF(NEW.activo=1,'Activo','Inactivo')))))
$$
DELIMITER ;


ALTER TABLE usuario
  ADD CHECK (nombre REGEXP '^[[:alpha:]]+( [[:alpha:]]+)*$'),
  ADD CHECK (apellido_paterno REGEXP '^[[:alpha:]]+( [[:alpha:]]+)*$'),
  ADD CHECK (apellido_materno IS NULL OR apellido_materno REGEXP '^[[:alpha:]]+( [[:alpha:]]+)*$'),
  ADD CHECK (carnet_identidad IS NULL OR carnet_identidad REGEXP '^[0-9]{6,8}$');
ALTER TABLE voluntario ADD CHECK (telefono REGEXP '^([+]591)?[0-9]{8}$');
ALTER TABLE actividad ADD CHECK (cupo > 0);
ALTER TABLE alerta ADD CHECK (area_ha IS NULL OR area_ha >= 0);
ALTER TABLE usuario ADD CHECK (activo IN (0,1));
ALTER TABLE voluntario ADD CHECK (activo IN (0,1));
ALTER TABLE sala ADD CHECK (activo IN (0,1));
ALTER TABLE zona ADD CHECK (activo IN (0,1));
ALTER TABLE alerta ADD CHECK (activo IN (0,1));
ALTER TABLE actividad ADD CHECK ((latitud IS NULL) = (longitud IS NULL)), ADD CHECK (latitud BETWEEN -90 AND 90), ADD CHECK (longitud BETWEEN -180 AND 180);
ALTER TABLE sala ADD CHECK ((latitud IS NULL) = (longitud IS NULL)), ADD CHECK (latitud BETWEEN -90 AND 90), ADD CHECK (longitud BETWEEN -180 AND 180);
ALTER TABLE alerta ADD CHECK ((latitud IS NULL) = (longitud IS NULL)), ADD CHECK (latitud BETWEEN -90 AND 90), ADD CHECK (longitud BETWEEN -180 AND 180);

DELIMITER $$
CREATE TRIGGER validar_edad_postulacion BEFORE INSERT ON solicitud FOR EACH ROW
BEGIN
    DECLARE nacimiento DATE;
    SELECT fecha_nacimiento INTO nacimiento FROM voluntario WHERE id_voluntario=NEW.id_voluntario;
    IF nacimiento IS NULL OR TIMESTAMPDIFF(YEAR, nacimiento, CURRENT_DATE) < 18 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT='La postulación requiere 18 años cumplidos.';
    END IF;
END$$

CREATE TRIGGER validar_etapa_capacitacion BEFORE UPDATE ON actividad FOR EACH ROW
BEGIN
    IF OLD.estado <> NEW.estado AND (
        OLD.estado IN ('Finalizada','Cancelada')
        OR (OLD.estado='En curso' AND NEW.estado<>'Finalizada')
        OR (NEW.estado='Cancelada' AND OLD.fecha_actividad<=NOW())
    ) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT='El cambio de estado no está permitido para esta capacitación.';
    END IF;
END$$
DELIMITER ;
