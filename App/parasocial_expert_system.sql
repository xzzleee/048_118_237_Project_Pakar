-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: May 17, 2026 at 03:05 PM
-- Server version: 10.4.28-MariaDB
-- PHP Version: 8.0.28

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `parasocial_expert_system`
--

-- --------------------------------------------------------

--
-- Table structure for table `dimensi`
--

CREATE TABLE `dimensi` (
  `id_dimensi` int(11) NOT NULL,
  `nama_dimensi` varchar(60) NOT NULL,
  `kode_dimensi` char(2) NOT NULL,
  `deskripsi` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `dimensi`
--

INSERT INTO `dimensi` (`id_dimensi`, `nama_dimensi`, `kode_dimensi`, `deskripsi`) VALUES
(1, 'Konsumsi Konten', 'D1', 'Seberapa aktif dan intens pengguna mengikuti dan mengonsumsi konten idola melalui berbagai media'),
(2, 'Hubungan Emosional', 'D2', 'Intensitas ikatan emosional yang dirasakan pengguna terhadap idola, termasuk empati dan proyeksi perasaan'),
(3, 'Perilaku Finansial', 'D3', 'Pola pengeluaran dan pengalokasian sumber daya finansial yang berkaitan dengan idola'),
(4, 'Persepsi Hubungan', 'D4', 'Keyakinan dan persepsi pengguna mengenai sifat hubungan antara dirinya dan idola'),
(5, 'Dampak Sosial', 'D5', 'Pengaruh parasocial relationship terhadap relasi sosial dan kehidupan bermasyarakat pengguna'),
(6, 'Perilaku Obsesif', 'D6', 'Pola pikir dan perilaku kompulsif atau obsesif yang berkaitan dengan idola');

-- --------------------------------------------------------

--
-- Table structure for table `gejala`
--

CREATE TABLE `gejala` (
  `id_gejala` int(11) NOT NULL,
  `kode_gejala` varchar(10) NOT NULL,
  `pertanyaan` text NOT NULL,
  `id_dimensi` int(11) NOT NULL,
  `urutan` int(11) NOT NULL DEFAULT 0,
  `cf_p1` decimal(3,2) NOT NULL DEFAULT 0.00,
  `cf_p2` decimal(3,2) NOT NULL DEFAULT 0.00,
  `cf_p3` decimal(3,2) NOT NULL DEFAULT 0.00
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `gejala`
--

INSERT INTO `gejala` (`id_gejala`, `kode_gejala`, `pertanyaan`, `id_dimensi`, `urutan`, `cf_p1`, `cf_p2`, `cf_p3`) VALUES
(1, 'D1G1', 'Saya menonton atau membaca konten idola saya secara rutin setiap hari', 1, 1, 0.70, 0.30, 0.10),
(2, 'D1G2', 'Saya mengikuti semua platform media sosial yang dimiliki idola saya', 1, 2, 0.60, 0.50, 0.20),
(3, 'D1G3', 'Saya rela mengorbankan waktu tidur demi mengikuti konten atau aktivitas idola', 1, 3, 0.20, 0.60, 0.50),
(4, 'D1G4', 'Saya aktif mengumpulkan informasi tentang kehidupan pribadi idola saya', 1, 4, 0.10, 0.50, 0.70),
(5, 'D1G5', 'Saya sering mendiskusikan idola saya dengan orang lain sebagai topik pembicaraan sehari-hari', 1, 5, 0.80, 0.30, 0.10),
(6, 'D2G1', 'Saya merasa sangat senang dan bersemangat ketika idola saya meraih prestasi atau sukses', 2, 6, 0.70, 0.40, 0.20),
(7, 'D2G2', 'Saya merasa sedih secara berlebihan ketika idola saya mengalami masalah atau kritik', 2, 7, 0.20, 0.70, 0.50),
(8, 'D2G3', 'Saya merasa idola saya memahami diri saya meski kami belum pernah bertemu sekalipun', 2, 8, 0.10, 0.80, 0.60),
(9, 'D2G4', 'Saya merasa kehilangan yang nyata ketika idola saya hiatus atau tidak aktif di publik', 2, 9, 0.20, 0.70, 0.50),
(10, 'D2G5', 'Saya pernah berbicara kepada foto atau poster idola saya seolah-olah mereka ada di sana', 2, 10, 0.00, 0.40, 0.80),
(11, 'D3G1', 'Saya membeli merchandise idola saya meskipun tidak selalu membutuhkannya', 3, 11, 0.60, 0.40, 0.20),
(12, 'D3G2', 'Saya mengalokasikan sebagian besar penghasilan atau uang saku untuk mendukung idola', 3, 12, 0.10, 0.60, 0.50),
(13, 'D3G3', 'Saya pernah berutang atau meminjam uang kepada orang lain demi membeli produk idola', 3, 13, 0.00, 0.30, 0.90),
(14, 'D3G4', 'Saya pernah mengabaikan kebutuhan pokok saya demi membeli produk atau tiket idola', 3, 14, 0.00, 0.30, 0.80),
(15, 'D3G5', 'Saya aktif berpartisipasi dalam kegiatan fandom seperti streaming, voting, atau donasi', 3, 15, 0.50, 0.60, 0.40),
(16, 'D4G1', 'Saya merasa idola saya mengenal saya secara personal meskipun tanpa interaksi langsung', 4, 16, 0.10, 0.70, 0.50),
(17, 'D4G2', 'Saya meyakini ada hubungan yang spesial dan unik antara saya dan idola saya', 4, 17, 0.00, 0.50, 0.90),
(18, 'D4G3', 'Saya percaya idola saya akan melakukan sesuatu yang baik untuk saya jika diminta', 4, 18, 0.00, 0.40, 0.80),
(19, 'D4G4', 'Saya sering memimpikan atau membayangkan hubungan romantis dengan idola saya', 4, 19, 0.10, 0.50, 0.70),
(20, 'D4G5', 'Saya merasa cemburu ketika idola saya terlihat dekat atau menjalin hubungan dengan orang lain', 4, 20, 0.10, 0.60, 0.70),
(21, 'D5G1', 'Saya menjalin pertemanan baru karena memiliki kesamaan kecintaan terhadap idola', 5, 21, 0.70, 0.40, 0.20),
(22, 'D5G2', 'Saya mengabaikan hubungan dengan keluarga atau teman demi berinteraksi tentang idola', 5, 22, 0.10, 0.50, 0.80),
(23, 'D5G3', 'Saya merasa marah atau defensif ketika ada orang yang mengkritik atau menjelekkan idola', 5, 23, 0.20, 0.60, 0.70),
(24, 'D5G4', 'Saya pernah memutus pertemanan dengan orang yang terus-menerus mengkritik idola saya', 5, 24, 0.00, 0.30, 0.90),
(25, 'D5G5', 'Saya mengubah penampilan atau gaya hidup saya agar menyerupai atau menyenangkan idola', 5, 25, 0.30, 0.50, 0.50),
(26, 'D6G1', 'Saya aktif mencoba mengetahui lokasi, jadwal, atau keberadaan idola secara real-time', 6, 26, 0.10, 0.40, 0.80),
(27, 'D6G2', 'Saya pernah membuat keputusan hidup penting (karir, pendidikan, tempat tinggal) berdasarkan idola', 6, 27, 0.00, 0.40, 0.90),
(28, 'D6G3', 'Identitas dan harga diri saya sangat bergantung pada status saya sebagai fans idola', 6, 28, 0.10, 0.50, 0.80),
(29, 'D6G4', 'Saya pernah melakukan tindakan yang melanggar hukum atau etika demi bisa dekat dengan idola', 6, 29, 0.00, 0.00, 1.00),
(30, 'D6G5', 'Pikiran tentang idola sering mengganggu konsentrasi saya dalam bekerja atau belajar', 6, 30, 0.10, 0.60, 0.70);

-- --------------------------------------------------------

--
-- Table structure for table `hasil_diagnosis`
--

CREATE TABLE `hasil_diagnosis` (
  `id_hasil` int(11) NOT NULL,
  `id_sesi` int(11) NOT NULL,
  `tingkat_hasil` enum('P1','P2','P3') NOT NULL,
  `cf_akhir` decimal(4,3) NOT NULL,
  `cf_p1` decimal(4,3) NOT NULL DEFAULT 0.000,
  `cf_p2` decimal(4,3) NOT NULL DEFAULT 0.000,
  `cf_p3` decimal(4,3) NOT NULL DEFAULT 0.000,
  `waktu_diagnosis` timestamp NOT NULL DEFAULT current_timestamp(),
  `interpretasi` text DEFAULT NULL,
  `rekomendasi` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `jawaban_sesi`
--

CREATE TABLE `jawaban_sesi` (
  `id_jawaban` int(11) NOT NULL,
  `id_sesi` int(11) NOT NULL,
  `id_gejala` int(11) NOT NULL,
  `cf_user` decimal(3,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `sesi_konsultasi`
--

CREATE TABLE `sesi_konsultasi` (
  `id_sesi` int(11) NOT NULL,
  `id_user` int(11) NOT NULL,
  `waktu_mulai` timestamp NOT NULL DEFAULT current_timestamp(),
  `waktu_selesai` timestamp NULL DEFAULT NULL,
  `status` enum('berlangsung','selesai','dibatalkan') DEFAULT 'berlangsung',
  `token_sesi` varchar(64) NOT NULL,
  `catatan` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id_user` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `tanggal_daftar` timestamp NOT NULL DEFAULT current_timestamp(),
  `is_active` tinyint(1) DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id_user`, `username`, `password_hash`, `tanggal_daftar`, `is_active`) VALUES
(1, 'hoonxly', '$2b$12$YBno4zxjyMx.oS9rn.sJKOnLGgHIMlCDYI7Wg6v2JHWFPgSZncqRK', '2026-05-17 02:26:05', 1);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `dimensi`
--
ALTER TABLE `dimensi`
  ADD PRIMARY KEY (`id_dimensi`),
  ADD UNIQUE KEY `kode_dimensi` (`kode_dimensi`);

--
-- Indexes for table `gejala`
--
ALTER TABLE `gejala`
  ADD PRIMARY KEY (`id_gejala`),
  ADD UNIQUE KEY `kode_gejala` (`kode_gejala`),
  ADD KEY `idx_dimensi` (`id_dimensi`);

--
-- Indexes for table `hasil_diagnosis`
--
ALTER TABLE `hasil_diagnosis`
  ADD PRIMARY KEY (`id_hasil`),
  ADD UNIQUE KEY `id_sesi` (`id_sesi`);

--
-- Indexes for table `jawaban_sesi`
--
ALTER TABLE `jawaban_sesi`
  ADD PRIMARY KEY (`id_jawaban`),
  ADD UNIQUE KEY `id_sesi` (`id_sesi`,`id_gejala`),
  ADD KEY `id_gejala` (`id_gejala`),
  ADD KEY `idx_sesi_jawaban` (`id_sesi`);

--
-- Indexes for table `sesi_konsultasi`
--
ALTER TABLE `sesi_konsultasi`
  ADD PRIMARY KEY (`id_sesi`),
  ADD UNIQUE KEY `token_sesi` (`token_sesi`),
  ADD KEY `idx_user_sesi` (`id_user`),
  ADD KEY `idx_status` (`status`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id_user`),
  ADD UNIQUE KEY `username` (`username`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `dimensi`
--
ALTER TABLE `dimensi`
  MODIFY `id_dimensi` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `gejala`
--
ALTER TABLE `gejala`
  MODIFY `id_gejala` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=31;

--
-- AUTO_INCREMENT for table `hasil_diagnosis`
--
ALTER TABLE `hasil_diagnosis`
  MODIFY `id_hasil` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `jawaban_sesi`
--
ALTER TABLE `jawaban_sesi`
  MODIFY `id_jawaban` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=98;

--
-- AUTO_INCREMENT for table `sesi_konsultasi`
--
ALTER TABLE `sesi_konsultasi`
  MODIFY `id_sesi` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=17;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id_user` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `gejala`
--
ALTER TABLE `gejala`
  ADD CONSTRAINT `gejala_ibfk_1` FOREIGN KEY (`id_dimensi`) REFERENCES `dimensi` (`id_dimensi`);

--
-- Constraints for table `hasil_diagnosis`
--
ALTER TABLE `hasil_diagnosis`
  ADD CONSTRAINT `hasil_diagnosis_ibfk_1` FOREIGN KEY (`id_sesi`) REFERENCES `sesi_konsultasi` (`id_sesi`) ON DELETE CASCADE;

--
-- Constraints for table `jawaban_sesi`
--
ALTER TABLE `jawaban_sesi`
  ADD CONSTRAINT `jawaban_sesi_ibfk_1` FOREIGN KEY (`id_sesi`) REFERENCES `sesi_konsultasi` (`id_sesi`) ON DELETE CASCADE,
  ADD CONSTRAINT `jawaban_sesi_ibfk_2` FOREIGN KEY (`id_gejala`) REFERENCES `gejala` (`id_gejala`);

--
-- Constraints for table `sesi_konsultasi`
--
ALTER TABLE `sesi_konsultasi`
  ADD CONSTRAINT `sesi_konsultasi_ibfk_1` FOREIGN KEY (`id_user`) REFERENCES `users` (`id_user`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
