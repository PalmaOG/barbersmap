-- MySQL dump 10.13  Distrib 8.0.42, for Win64 (x86_64)
--
-- Host: localhost    Database: barbersmap
-- ------------------------------------------------------
-- Server version	8.0.42

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `barber_portfolio`
--

DROP TABLE IF EXISTS `barber_portfolio`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `barber_portfolio` (
  `id` int unsigned NOT NULL AUTO_INCREMENT,
  `barber_id` mediumint unsigned NOT NULL,
  `photo_url` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `position` tinyint unsigned DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `idx_barber_pos` (`barber_id`,`position`),
  CONSTRAINT `barber_portfolio_ibfk_1` FOREIGN KEY (`barber_id`) REFERENCES `barbers` (`id`) ON DELETE CASCADE,
  CONSTRAINT `barber_portfolio_chk_1` CHECK ((`position` between 1 and 5))
) ENGINE=InnoDB AUTO_INCREMENT=386 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `barber_portfolio`
--

LOCK TABLES `barber_portfolio` WRITE;
/*!40000 ALTER TABLE `barber_portfolio` DISABLE KEYS */;
INSERT INTO `barber_portfolio` VALUES (341,72,'AgACAgIAAxkBAAIRiWiLhrNK4GJ9DV6xDdgfWBqddnmZAAKJ9TEbj-NgSLCDFGlrOxF-AQADAgADeAADNgQ',1,'2025-07-31 15:08:09'),(342,72,'AgACAgIAAxkBAAIRi2iLhreQWUdhXHzFL7UgCHQb9rYoAAKL9TEbj-NgSOQuKzDEiBNeAQADAgADeAADNgQ',2,'2025-07-31 15:08:09'),(343,72,'AgACAgIAAxkBAAIRjWiLhrydiOmZzl5FZBACR2SEuG2lAAKM9TEbj-NgSFoXew8Oph-IAQADAgADeAADNgQ',3,'2025-07-31 15:08:09'),(344,72,'AgACAgIAAxkBAAIRi2iLhreQWUdhXHzFL7UgCHQb9rYoAAKL9TEbj-NgSOQuKzDEiBNeAQADAgADeAADNgQ',4,'2025-07-31 15:08:09'),(345,72,'AgACAgIAAxkBAAIRjWiLhrydiOmZzl5FZBACR2SEuG2lAAKM9TEbj-NgSFoXew8Oph-IAQADAgADeAADNgQ',5,'2025-07-31 15:08:09'),(381,75,'AgACAgIAAxkBAAIXmWiOR3JgKSSrXVyO8rjZFT6akRbLAAI39DEbLu5wSBXYL8g82_eNAQADAgADeQADNgQ',1,'2025-08-02 17:15:38'),(382,75,'AgACAgIAAxkBAAIXmWiOR3JgKSSrXVyO8rjZFT6akRbLAAI39DEbLu5wSBXYL8g82_eNAQADAgADeQADNgQ',2,'2025-08-02 17:15:38'),(383,75,'AgACAgIAAxkBAAIXmWiOR3JgKSSrXVyO8rjZFT6akRbLAAI39DEbLu5wSBXYL8g82_eNAQADAgADeQADNgQ',3,'2025-08-02 17:15:38'),(384,75,'AgACAgIAAxkBAAIXn2iOR4NdmyHAXSrYs1Gb7RUW3DhbAAI49DEbLu5wSEuX1voSjYtJAQADAgADeAADNgQ',4,'2025-08-02 17:15:38'),(385,75,'AgACAgIAAxkBAAIXmWiOR3JgKSSrXVyO8rjZFT6akRbLAAI39DEbLu5wSBXYL8g82_eNAQADAgADeQADNgQ',5,'2025-08-02 17:15:38');
/*!40000 ALTER TABLE `barber_portfolio` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `barber_services`
--

DROP TABLE IF EXISTS `barber_services`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `barber_services` (
  `id` mediumint unsigned NOT NULL AUTO_INCREMENT,
  `barber_id` mediumint unsigned NOT NULL,
  `category_id` tinyint unsigned NOT NULL,
  `name` varchar(64) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `price` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `idx_barber` (`barber_id`),
  KEY `idx_category` (`category_id`),
  KEY `idx_price` (`price`),
  CONSTRAINT `barber_services_ibfk_1` FOREIGN KEY (`barber_id`) REFERENCES `barbers` (`id`) ON DELETE CASCADE,
  CONSTRAINT `barber_services_ibfk_2` FOREIGN KEY (`category_id`) REFERENCES `haircut_categories` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=161 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `barber_services`
--

LOCK TABLES `barber_services` WRITE;
/*!40000 ALTER TABLE `barber_services` DISABLE KEYS */;
INSERT INTO `barber_services` VALUES (147,72,2,'Стрижка длинных волос','123.00','2025-07-31 15:08:09'),(160,75,3,'Стрижка бороды','123fmd','2025-08-02 17:15:39');
/*!40000 ALTER TABLE `barber_services` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `barbers`
--

DROP TABLE IF EXISTS `barbers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `barbers` (
  `id` mediumint unsigned NOT NULL AUTO_INCREMENT,
  `user_id` bigint NOT NULL,
  `city_id` smallint unsigned NOT NULL,
  `metro_id` smallint unsigned DEFAULT NULL,
  `description` text COLLATE utf8mb4_unicode_ci,
  `experience_years` tinyint unsigned DEFAULT '0',
  `status` enum('active','draft','pending','hidden','banned') COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `instagram` varchar(64) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `whatsapp` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `telegram` varchar(64) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `rating` decimal(3,2) DEFAULT '0.00',
  `view_count` mediumint unsigned DEFAULT '0',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `idx_city_status` (`city_id`,`status`),
  KEY `idx_experience` (`experience_years`),
  KEY `idx_rating` (`rating`),
  KEY `idx_created` (`created_at`),
  KEY `idx_metro` (`metro_id`),
  CONSTRAINT `barbers_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`telegram_id`) ON DELETE CASCADE,
  CONSTRAINT `barbers_ibfk_2` FOREIGN KEY (`city_id`) REFERENCES `cities` (`id`) ON DELETE CASCADE,
  CONSTRAINT `barbers_ibfk_metro` FOREIGN KEY (`metro_id`) REFERENCES `metro_stations` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=76 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `barbers`
--

LOCK TABLES `barbers` WRITE;
/*!40000 ALTER TABLE `barbers` DISABLE KEYS */;
INSERT INTO `barbers` VALUES (72,717149527,143,NULL,'alsndlasndln',2,'active','фыв','фыв','фыв',0.00,0,'2025-07-31 15:08:09'),(75,589967620,143,NULL,'ansdl;nasd;nasd',3,'pending','с ыдвс','сывс','ывс',0.00,0,'2025-08-02 17:15:38');
/*!40000 ALTER TABLE `barbers` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `cities`
--

DROP TABLE IF EXISTS `cities`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `cities` (
  `id` smallint unsigned NOT NULL AUTO_INCREMENT,
  `name` varchar(64) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_active` tinyint(1) DEFAULT '1',
  PRIMARY KEY (`id`),
  KEY `idx_city_active` (`is_active`)
) ENGINE=InnoDB AUTO_INCREMENT=212 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cities`
--

LOCK TABLES `cities` WRITE;
/*!40000 ALTER TABLE `cities` DISABLE KEYS */;
INSERT INTO `cities` VALUES (1,'Москва',0),(2,'Санкт-Петербург',0),(3,'Новосибирск',0),(4,'Екатеринбург',0),(5,'Казань',0),(6,'Нижний Новгород',0),(7,'Челябинск',0),(8,'Самара',0),(9,'Омск',0),(10,'Ростов-на-Дону',0),(11,'Уфа',0),(12,'Красноярск',0),(13,'Пермь',0),(14,'Воронеж',0),(15,'Волгоград',0),(16,'Краснодар',0),(17,'Саратов',0),(18,'Тюмень',0),(19,'Тольятти',0),(20,'Ижевск',0),(21,'Барнаул',0),(22,'Ульяновск',0),(23,'Иркутск',0),(24,'Хабаровск',0),(25,'Ярославль',0),(26,'Владивосток',0),(27,'Махачкала',0),(28,'Томск',0),(29,'Оренбург',0),(30,'Кемерово',0),(31,'Новокузнецк',0),(32,'Рязань',0),(33,'Астрахань',0),(34,'Набережные Челны',0),(35,'Пенза',0),(36,'Липецк',0),(37,'Киров',0),(38,'Чебоксары',0),(39,'Тула',0),(40,'Калининград',0),(41,'Балашиха',0),(42,'Курск',0),(43,'Севастополь',0),(44,'Сочи',0),(45,'Ставрополь',0),(46,'Улан-Удэ',0),(47,'Тверь',0),(48,'Магнитогорск',0),(49,'Иваново',0),(50,'Брянск',0),(51,'Архангельск',0),(52,'Владимир',0),(53,'Чита',0),(54,'Грозный',0),(55,'Калуга',0),(56,'Смоленск',0),(57,'Волжский',0),(58,'Череповец',0),(59,'Орёл',0),(60,'Вологда',0),(61,'Саранск',0),(62,'Якутск',0),(63,'Сургут',0),(64,'Владикавказ',0),(65,'Мурманск',0),(66,'Кострома',0),(67,'Новороссийск',0),(68,'Йошкар-Ола',0),(69,'Химки',0),(70,'Таганрог',0),(71,'Сыктывкар',0),(72,'Нальчик',0),(73,'Нижневартовск',0),(74,'Шахты',0),(75,'Дзержинск',0),(76,'Орск',0),(77,'Бийск',0),(78,'Ангарск',0),(79,'Благовещенск',0),(80,'Прокопьевск',0),(81,'Старый Оскол',0),(82,'Златоуст',0),(83,'Рубцовск',0),(84,'Балаково',0),(85,'Северодвинск',0),(86,'Петрозаводск',0),(87,'Назрань',0),(88,'Сызрань',0),(89,'Норильск',0),(90,'Зеленодольск',0),(91,'Новочебоксарск',0),(92,'Майкоп',0),(93,'Копейск',0),(94,'Железнодорожный',0),(95,'Миасс',0),(96,'Альметьевск',0),(97,'Ленинск-Кузнецкий',0),(98,'Кисловодск',0),(99,'Серпухов',0),(100,'Новомосковск',0),(101,'Первоуральск',0),(102,'Нефтекамск',0),(103,'Димитровград',0),(104,'Нефтеюганск',0),(105,'Кызыл',0),(106,'Октябрьский',0),(107,'Черкесск',0),(108,'Дербент',0),(109,'Орехово-Зуево',0),(110,'Камышин',0),(111,'Невинномысск',0),(112,'Красногорск',0),(113,'Батайск',0),(114,'Новый Уренгой',0),(115,'Сергиев Посад',0),(116,'Элиста',0),(117,'Арзамас',0),(118,'Бердск',0),(119,'Ногинск',0),(120,'Щёлково',0),(121,'Ковров',0),(122,'Междуреченск',0),(123,'Лесосибирск',0),(124,'Саяногорск',0),(125,'Ачинск',0),(126,'Елец',0),(127,'Воткинск',0),(128,'Глазов',0),(129,'Жуковский',0),(130,'Уссурийск',0),(131,'Сарапул',0),(132,'Россошь',0),(133,'Бор',0),(134,'Кузнецк',0),(135,'Бугульма',0),(136,'Губкинский',0),(137,'Киселёвск',0),(138,'Ессентуки',0),(139,'Лобня',0),(140,'Чапаевск',0),(141,'Мичуринск',0),(142,'Анапа',0),(143,'Геленджик',0),(144,'Кропоткин',0),(145,'Клин',0),(146,'Долгопрудный',0),(147,'Дубна',0),(148,'Реутов',0),(149,'Железногорск',0),(150,'Находка',0),(151,'Ухта',0),(152,'Белово',0),(153,'Верхняя Пышма',0),(154,'Северск',0),(155,'Азов',0),(156,'Бузулук',0),(157,'Гатчина',0),(158,'Клинцы',0),(159,'Чайковский',0),(160,'Юрга',0),(161,'Минеральные Воды',0),(162,'Елабуга',0),(163,'Троицк',0),(164,'Лысьва',0),(165,'Балашов',0),(166,'Туапсе',0),(167,'Ступино',0),(168,'Павловский Посад',0),(169,'Славянск-на-Кубани',0),(170,'Кинешма',0),(171,'Канск',0),(172,'Биробиджан',0),(173,'Ленинск',0),(174,'Краснокаменск',0),(175,'Феодосия',0),(176,'Зеленогорск',0),(177,'Сосновый Бор',0),(178,'Кудымкар',0),(179,'Лабинск',0),(180,'Александров',0),(181,'Гусь-Хрустальный',0),(182,'Моршанск',0),(183,'Ревда',0),(184,'Вязники',0),(185,'Выборг',0),(186,'Боровичи',0),(187,'Белорецк',0),(188,'Кумертау',0),(189,'Снежинск',0),(190,'Котовск',0),(191,'Лениногорск',0),(192,'Тихорецк',0),(193,'Амурск',0),(194,'Когалым',0),(195,'Курчатов',0),(196,'Горно-Алтайск',0),(197,'Полярные Зори',0),(198,'Лабытнанги',0),(199,'Печора',0),(200,'Советск',0),(201,'Шумиха',0),(202,'Белая Калитва',0),(203,'Карачаевск',0),(204,'Кизляр',0),(205,'Алушта',0),(206,'Медногорск',0),(207,'Поронайск',0),(208,'Нарьян-Мар',0),(209,'Островной',0),(210,'Певек',0);
/*!40000 ALTER TABLE `cities` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `favorites`
--

DROP TABLE IF EXISTS `favorites`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `favorites` (
  `id` int unsigned NOT NULL AUTO_INCREMENT,
  `client_id` bigint NOT NULL,
  `barber_id` mediumint unsigned NOT NULL,
  `added_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `client_id` (`client_id`,`barber_id`),
  KEY `barber_id` (`barber_id`),
  KEY `idx_client` (`client_id`),
  CONSTRAINT `favorites_ibfk_1` FOREIGN KEY (`client_id`) REFERENCES `users` (`telegram_id`) ON DELETE CASCADE,
  CONSTRAINT `favorites_ibfk_2` FOREIGN KEY (`barber_id`) REFERENCES `barbers` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `favorites`
--

LOCK TABLES `favorites` WRITE;
/*!40000 ALTER TABLE `favorites` DISABLE KEYS */;
/*!40000 ALTER TABLE `favorites` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `haircut_categories`
--

DROP TABLE IF EXISTS `haircut_categories`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `haircut_categories` (
  `id` tinyint unsigned NOT NULL AUTO_INCREMENT,
  `name` varchar(64) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `type` enum('short','long','beard') CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_type` (`type`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `haircut_categories`
--

LOCK TABLES `haircut_categories` WRITE;
/*!40000 ALTER TABLE `haircut_categories` DISABLE KEYS */;
INSERT INTO `haircut_categories` VALUES (1,'Короткие волосы','short'),(2,'Длинные волосы','long'),(3,'Борода','beard');
/*!40000 ALTER TABLE `haircut_categories` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `haircut_guide`
--

DROP TABLE IF EXISTS `haircut_guide`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `haircut_guide` (
  `id` bigint unsigned NOT NULL AUTO_INCREMENT,
  `category_id` tinyint unsigned NOT NULL,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  `styling_tips` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  PRIMARY KEY (`id`),
  KEY `idx_category` (`category_id`),
  FULLTEXT KEY `ft_search` (`name`,`description`),
  CONSTRAINT `haircut_guide_ibfk_1` FOREIGN KEY (`category_id`) REFERENCES `haircut_categories` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=19 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `haircut_guide`
--

LOCK TABLES `haircut_guide` WRITE;
/*!40000 ALTER TABLE `haircut_guide` DISABLE KEYS */;
INSERT INTO `haircut_guide` VALUES (1,1,'Тейпер Фейд','','Пудра'),(2,1,'Средний Фейд',NULL,'Матовая помада'),(3,1,'Сайд Пат',NULL,'Паста/помада '),(4,1,' Крю Кат',NULL,'Пудра/Глина'),(5,2,'Шторы',NULL,'Спрей с морской солью'),(6,1,'Цезарь',NULL,'Не нужна'),(7,1,'Френч Кроп',NULL,'Пудра'),(8,1,'Кроп',NULL,'Пудра/глина'),(9,2,'СликБэк',NULL,'Паста/глина'),(10,1,'Берст Фейд',NULL,'Пудра'),(11,2,'Маллет',NULL,'Глина/пудра'),(12,2,'Мод',NULL,'индивидуально'),(13,2,'Квифф',NULL,'Глина/паста'),(14,3,'Итальянская борода',NULL,NULL),(15,3,'Борода с небольшим переходом',NULL,NULL),(16,3,'Борода с переходом',NULL,NULL),(17,3,'Борода с переходом у виска',NULL,NULL),(18,3,'Угловатая борода',NULL,NULL);
/*!40000 ALTER TABLE `haircut_guide` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `haircut_guide_photos`
--

DROP TABLE IF EXISTS `haircut_guide_photos`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `haircut_guide_photos` (
  `id` bigint unsigned NOT NULL AUTO_INCREMENT,
  `haircut_id` bigint unsigned NOT NULL,
  `photo_url` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_primary` tinyint(1) DEFAULT '1',
  PRIMARY KEY (`id`),
  KEY `idx_haircut_primary` (`haircut_id`,`is_primary`),
  CONSTRAINT `haircut_guide_photos_ibfk_1` FOREIGN KEY (`haircut_id`) REFERENCES `haircut_guide` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=37 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `haircut_guide_photos`
--

LOCK TABLES `haircut_guide_photos` WRITE;
/*!40000 ALTER TABLE `haircut_guide_photos` DISABLE KEYS */;
INSERT INTO `haircut_guide_photos` VALUES (19,1,'AgACAgIAAxkBAAIVS2hdu7h4TiLTjPdVk2JyLoKQOkv6AALq-jEbwRbpSpnDZ7GO8o5eAQADAgADeQADNgQ',1),(20,2,'AgACAgIAAxkBAAIVVWhdvgwGgcdAlMQx1MBQyrOh6XZ1AALw-jEbwRbpSrMPevTIlg90AQADAgADeQADNgQ',1),(21,3,'AgACAgIAAxkBAAIVWWhdviyxltfJ9JQ6aOYtju4Vcz1VAALy-jEbwRbpSj3h9MIIJHxDAQADAgADeQADNgQ',1),(22,4,'AgACAgIAAxkBAAIVW2hdvjlTMyJSVErJRgE-0gkVlUSQAALz-jEbwRbpSmSMRSHtHYobAQADAgADeAADNgQ',1),(23,5,'AgACAgIAAxkBAAIVXWhdvkLnCCi5tjWdRbWS1pNmNUj0AAL0-jEbwRbpStBySU2xIUliAQADAgADeQADNgQ',1),(24,6,'AgACAgIAAxkBAAIVX2hdvlQpJur0oWt-cLwNY99v_gwsAAL88zEbn-jxSovgHsre2KCqAQADAgADeAADNgQ',1),(25,7,'AgACAgIAAxkBAAIVYWhdvlmLI8AwgerZ9PAGJwbyml7vAAKK8zEbxYvxSlQLEjmBA4EfAQADAgADeQADNgQ',1),(26,8,'AgACAgIAAxkBAAIVY2hdvmDJQD8xCHOX4ZPjv3MUcqH-AAL1-jEbwRbpSnmX-SouJdzgAQADAgADeAADNgQ',1),(27,9,'AgACAgIAAxkBAAIVZWhdvmYb0E-x1MwRbX18osw7gh-8AAL6-jEbwRbpSkGvIBMIuZ3TAQADAgADeAADNgQ',1),(28,10,'AgACAgIAAxkBAAIVZ2hdvmtEDHcuVYGeivRm_1v_1P5mAAL9-jEbwRbpSqCPeYpswNVEAQADAgADeQADNgQ',1),(29,11,'AgACAgIAAxkBAAIVaWhdvndrvxe0pW1fEChtiSz3MZ7YAAL--jEbwRbpSiPjMjvG1u71AQADAgADeQADNgQ',1),(30,12,'AgACAgIAAxkBAAIVa2hdvnzqVq0zis6zgNx7PxmPDKfsAAL_-jEbwRbpSr3E1uR6ahUVAQADAgADeAADNgQ',1),(31,13,'AgACAgIAAxkBAAIVbWhdvoPNcNtKqQ3IA92byhYtvDrdAAP7MRvBFulKdBn8rvJ82BcBAAMCAAN5AAM2BA',1),(32,14,'AgACAgIAAxkBAAIVb2hdvox9-WbNZmjw1yXQmH0dMl8EAAIB-zEbwRbpSsSPmUE0Jup3AQADAgADeQADNgQ',1),(33,15,'AgACAgIAAxkBAAIVcWhdvpK3aag4LSTrhUOHac-bwi4JAAIC-zEbwRbpSiYKSeiphpHYAQADAgADeAADNgQ',1),(34,16,'AgACAgIAAxkBAAIVc2hdvpe_eksx9DmKFKxkLYhX3_-JAAID-zEbwRbpShMOBPj7tSAPAQADAgADeQADNgQ',1),(35,17,'AgACAgIAAxkBAAIVdWhdvqCWQQABbaTZfBMUhONxRBbYPQACBfsxG8EW6UrcI_Y824sMwgEAAwIAA3kAAzYE',1),(36,18,'AgACAgIAAxkBAAIVd2hdvqanJnKAf3IaQ2hPxV5tk4m4AAIG-zEbwRbpSiGdl7bbFFr8AQADAgADeQADNgQ',1);
/*!40000 ALTER TABLE `haircut_guide_photos` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `metro_stations`
--

DROP TABLE IF EXISTS `metro_stations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `metro_stations` (
  `id` smallint unsigned NOT NULL AUTO_INCREMENT,
  `city_id` smallint unsigned NOT NULL,
  `name` varchar(64) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_active` tinyint(1) DEFAULT '1',
  PRIMARY KEY (`id`),
  KEY `idx_city_active` (`city_id`,`is_active`),
  CONSTRAINT `metro_stations_ibfk_1` FOREIGN KEY (`city_id`) REFERENCES `cities` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=574 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `metro_stations`
--

LOCK TABLES `metro_stations` WRITE;
/*!40000 ALTER TABLE `metro_stations` DISABLE KEYS */;
INSERT INTO `metro_stations` VALUES (287,1,'Авиамоторная',1),(288,1,'Автозаводская',1),(289,1,'Академическая',1),(290,1,'Александровский сад',1),(291,1,'Алексеевская',1),(292,1,'Алтуфьево',1),(293,1,'Аннино',1),(294,1,'Арбатская',1),(295,1,'Аэропорт',1),(296,1,'Бабушкинская',1),(297,1,'Багратионовская',1),(298,1,'Баррикадная',1),(299,1,'Бауманская',1),(300,1,'Беговая',1),(301,1,'Белорусская',1),(302,1,'Беляево',1),(303,1,'Бибирево',1),(304,1,'Библиотека им. Ленина',1),(305,1,'Боровицкая',1),(306,1,'Ботанический сад',1),(307,1,'Братиславская',1),(308,1,'Бульвар Дмитрия Донского',1),(309,1,'Бунинская аллея',1),(310,1,'Варшавская',1),(311,1,'ВДНХ',1),(312,1,'Владыкино',1),(313,1,'Водный стадион',1),(314,1,'Войковская',1),(315,1,'Волгоградский проспект',1),(316,1,'Волжская',1),(317,1,'Волоколамская',1),(318,1,'Воробьёвы горы',1),(319,1,'Выставочная',1),(320,1,'Выхино',1),(321,1,'Деловой центр',1),(322,1,'Динамо',1),(323,1,'Дмитровская',1),(324,1,'Добрынинская',1),(325,1,'Домодедовская',1),(326,1,'Дубровка',1),(327,1,'Жулебино',1),(328,1,'Зябликово',1),(329,1,'Измайловская',1),(330,1,'Калужская',1),(331,1,'Кантемировская',1),(332,1,'Каховская',1),(333,1,'Каширская',1),(334,1,'Киевская',1),(335,1,'Китай-город',1),(336,1,'Кожуховская',1),(337,1,'Коломенская',1),(338,1,'Комсомольская',1),(339,1,'Коньково',1),(340,1,'Красногвардейская',1),(341,1,'Краснопресненская',1),(342,1,'Красносельская',1),(343,1,'Красные Ворота',1),(344,1,'Крестьянская застава',1),(345,1,'Кропоткинская',1),(346,1,'Крылатское',1),(347,1,'Кузнецкий Мост',1),(348,1,'Кузьминки',1),(349,1,'Кунцевская',1),(350,1,'Курская',1),(351,1,'Кутузовская',1),(352,1,'Ленинский проспект',1),(353,1,'Лубянка',1),(354,1,'Люблино',1),(355,1,'Марксистская',1),(356,1,'Марьина Роща',1),(357,1,'Марьино',1),(358,1,'Маяковская',1),(359,1,'Медведково',1),(360,1,'Международная',1),(361,1,'Менделеевская',1),(362,1,'Митино',1),(363,1,'Молодёжная',1),(364,1,'Нагатинская',1),(365,1,'Нагорная',1),(366,1,'Нахимовский проспект',1),(367,1,'Новогиреево',1),(368,1,'Новокосино',1),(369,1,'Новокузнецкая',1),(370,1,'Новослободская',1),(371,1,'Новые Черёмушки',1),(372,1,'Октябрьская',1),(373,1,'Октябрьское поле',1),(374,1,'Орехово',1),(375,1,'Отрадное',1),(376,1,'Охотный ряд',1),(377,1,'Павелецкая',1),(378,1,'Парк культуры',1),(379,1,'Парк Победы',1),(380,1,'Партизанская',1),(381,1,'Первомайская',1),(382,1,'Перово',1),(383,1,'Петровско-Разумовская',1),(384,1,'Печатники',1),(385,1,'Пионерская',1),(386,1,'Планерная',1),(387,1,'Площадь Ильича',1),(388,1,'Площадь Революции',1),(389,1,'Полежаевская',1),(390,1,'Полянка',1),(391,1,'Пражская',1),(392,1,'Преображенская площадь',1),(393,1,'Пролетарская',1),(394,1,'Проспект Вернадского',1),(395,1,'Проспект Мира',1),(396,1,'Профсоюзная',1),(397,1,'Пушкинская',1),(398,1,'Речной вокзал',1),(399,1,'Рижская',1),(400,1,'Римская',1),(401,1,'Рязанский проспект',1),(402,1,'Савеловская',1),(403,1,'Свиблово',1),(404,1,'Севастопольская',1),(405,1,'Семёновская',1),(406,1,'Серпуховская',1),(407,1,'Славянский бульвар',1),(408,1,'Смоленская',1),(409,1,'Сокол',1),(410,1,'Сокольники',1),(411,1,'Спортивная',1),(412,1,'Сретенский бульвар',1),(413,1,'Строгино',1),(414,1,'Студенческая',1),(415,1,'Сухаревская',1),(416,1,'Сходненская',1),(417,1,'Таганская',1),(418,1,'Тверская',1),(419,1,'Театральная',1),(420,1,'Текстильщики',1),(421,1,'Тёплый Стан',1),(422,1,'Тимирязевская',1),(423,1,'Третьяковская',1),(424,1,'Трубная',1),(425,1,'Тульская',1),(426,1,'Тургеневская',1),(427,1,'Тушинская',1),(428,1,'Улица 1905 года',1),(429,1,'Улица Академика Янгеля',1),(430,1,'Улица Горчакова',1),(431,1,'Улица Скобелевская',1),(432,1,'Университет',1),(433,1,'Филевский парк',1),(434,1,'Фили',1),(435,1,'Фрунзенская',1),(436,1,'Царицыно',1),(437,1,'Цветной бульвар',1),(438,1,'Черкизовская',1),(439,1,'Чертановская',1),(440,1,'Чеховская',1),(441,1,'Чистые пруды',1),(442,1,'Чкаловская',1),(443,1,'Шаболовская',1),(444,1,'Шоссе Энтузиастов',1),(445,1,'Щёлковская',1),(446,1,'Щукинская',1),(447,1,'Электрозаводская',1),(448,1,'Юго-Западная',1),(449,1,'Южная',1),(450,1,'Ясенево',1),(451,2,'Автово',1),(452,2,'Адмиралтейская',1),(453,2,'Академическая',1),(454,2,'Балтийская',1),(455,2,'Бухарестская',1),(456,2,'Василеостровская',1),(457,2,'Владимирская',1),(458,2,'Волковская',1),(459,2,'Выборгская',1),(460,2,'Горьковская',1),(461,2,'Гостиный двор',1),(462,2,'Гражданский проспект',1),(463,2,'Девяткино',1),(464,2,'Достоевская',1),(465,2,'Елизаровская',1),(466,2,'Звёздная',1),(467,2,'Звенигородская',1),(468,2,'Кировский завод',1),(469,2,'Комендантский проспект',1),(470,2,'Крестовский остров',1),(471,2,'Купчино',1),(472,2,'Ладожская',1),(473,2,'Ленинский проспект',1),(474,2,'Лесная',1),(475,2,'Лиговский проспект',1),(476,2,'Ломоносовская',1),(477,2,'Маяковская',1),(478,2,'Международная',1),(479,2,'Московская',1),(480,2,'Московские ворота',1),(481,2,'Нарвская',1),(482,2,'Невский проспект',1),(483,2,'Новочеркасская',1),(484,2,'Обухово',1),(485,2,'Озерки',1),(486,2,'Парк Победы',1),(487,2,'Парнас',1),(488,2,'Петроградская',1),(489,2,'Пионерская',1),(490,2,'Площадь Александра Невского',1),(491,2,'Площадь Восстания',1),(492,2,'Площадь Ленина',1),(493,2,'Площадь Мужества',1),(494,2,'Политехническая',1),(495,2,'Приморская',1),(496,2,'Пролетарская',1),(497,2,'Проспект Большевиков',1),(498,2,'Проспект Ветеранов',1),(499,2,'Проспект Просвещения',1),(500,2,'Пушкинская',1),(501,2,'Рыбацкое',1),(502,2,'Садовая',1),(503,2,'Сенная площадь',1),(504,2,'Спасская',1),(505,2,'Спортивная',1),(506,2,'Старая Деревня',1),(507,2,'Технологический институт',1),(508,2,'Удельная',1),(509,2,'Улица Дыбенко',1),(510,2,'Фрунзенская',1),(511,2,'Чёрная речка',1),(512,2,'Чернышевская',1),(513,2,'Чкаловская',1),(514,2,'Электросила',1),(515,3,'Площадь Гарина-Михайловского',1),(516,3,'Сибирская',1),(517,3,'Маршала Покрышкина',1),(518,3,'Берёзовая роща',1),(519,3,'Гагаринская',1),(520,3,'Заельцовская',1),(521,3,'Красный проспект',1),(522,3,'Площадь Ленина',1),(523,3,'Октябрьская',1),(524,3,'Речной вокзал',1),(525,3,'Студенческая',1),(526,3,'Площадь Маркса',1),(527,3,'Золотая Нива',1),(528,4,'Проспект Космонавтов',1),(529,4,'Уралмаш',1),(530,4,'Машиностроителей',1),(531,4,'Уральская',1),(532,4,'Динамо',1),(533,4,'Площадь 1905 года',1),(534,4,'Геологическая',1),(535,4,'Чкаловская',1),(536,4,'Ботаническая',1),(537,5,'Проспект Победы',1),(538,5,'Горки',1),(539,5,'Аметьево',1),(540,5,'Суконная слобода',1),(541,5,'Площадь Габдуллы Тукая',1),(542,5,'Кремлёвская',1),(543,5,'Козья слобода',1),(544,5,'Яшьлек',1),(545,5,'Северный вокзал',1),(546,5,'Авиастроительная',1),(547,5,'Дубравная',1),(548,6,'Горьковская',1),(549,6,'Московская',1),(550,6,'Чкаловская',1),(551,6,'Ленинская',1),(552,6,'Заречная',1),(553,6,'Двигатель Революции',1),(554,6,'Пролетарская',1),(555,6,'Автозаводская',1),(556,6,'Комсомольская',1),(557,6,'Кировская',1),(558,6,'Парк Культуры',1),(559,6,'Стрелка',1),(560,6,'Сенная',1),(561,6,'Московское шоссе',1),(562,8,'Юнгородок',1),(563,8,'Кировская',1),(564,8,'Безымянка',1),(565,8,'Победа',1),(566,8,'Советская',1),(567,8,'Спортивная',1),(568,8,'Гагаринская',1),(569,8,'Московская',1),(570,8,'Российская',1),(571,8,'Алабинская',1),(572,8,'Самарская',1),(573,2,'Горный институ',1);
/*!40000 ALTER TABLE `metro_stations` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `reviews`
--

DROP TABLE IF EXISTS `reviews`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `reviews` (
  `id` int unsigned NOT NULL AUTO_INCREMENT,
  `barber_id` mediumint unsigned NOT NULL,
  `client_id` bigint NOT NULL,
  `rating` tinyint unsigned NOT NULL,
  `comment` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `client_id` (`client_id`),
  KEY `idx_barber_rating` (`barber_id`,`rating`),
  KEY `idx_created` (`created_at`),
  CONSTRAINT `reviews_ibfk_1` FOREIGN KEY (`barber_id`) REFERENCES `barbers` (`id`) ON DELETE CASCADE,
  CONSTRAINT `reviews_ibfk_2` FOREIGN KEY (`client_id`) REFERENCES `users` (`telegram_id`) ON DELETE CASCADE,
  CONSTRAINT `reviews_chk_1` CHECK ((`rating` between 1 and 5))
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `reviews`
--

LOCK TABLES `reviews` WRITE;
/*!40000 ALTER TABLE `reviews` DISABLE KEYS */;
/*!40000 ALTER TABLE `reviews` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `user_city_selections`
--

DROP TABLE IF EXISTS `user_city_selections`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user_city_selections` (
  `user_id` bigint NOT NULL,
  `city_id` smallint unsigned NOT NULL,
  `selected_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`user_id`,`city_id`),
  KEY `city_id` (`city_id`),
  CONSTRAINT `user_city_selections_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`telegram_id`) ON DELETE CASCADE,
  CONSTRAINT `user_city_selections_ibfk_2` FOREIGN KEY (`city_id`) REFERENCES `cities` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user_city_selections`
--

LOCK TABLES `user_city_selections` WRITE;
/*!40000 ALTER TABLE `user_city_selections` DISABLE KEYS */;
/*!40000 ALTER TABLE `user_city_selections` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `user_roles`
--

DROP TABLE IF EXISTS `user_roles`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user_roles` (
  `user_id` bigint NOT NULL,
  `role` enum('client','barber','admin') CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_active` tinyint(1) DEFAULT '1',
  PRIMARY KEY (`user_id`,`role`),
  KEY `idx_role_status` (`role`,`is_active`),
  CONSTRAINT `user_roles_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`telegram_id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user_roles`
--

LOCK TABLES `user_roles` WRITE;
/*!40000 ALTER TABLE `user_roles` DISABLE KEYS */;
INSERT INTO `user_roles` VALUES (589967620,'barber',1),(717149527,'barber',1),(589967620,'admin',0);
/*!40000 ALTER TABLE `user_roles` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` bigint unsigned NOT NULL AUTO_INCREMENT,
  `telegram_id` bigint NOT NULL,
  `username` varchar(64) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `first_name` varchar(64) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `telegram_id` (`telegram_id`),
  KEY `idx_telegram` (`telegram_id`)
) ENGINE=InnoDB AUTO_INCREMENT=27 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (24,717149527,'amicaamea','Olga','2025-07-14 23:42:04'),(26,589967620,'Palma_og','Lil palma','2025-08-02 17:14:10');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `view_statistics`
--

DROP TABLE IF EXISTS `view_statistics`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `view_statistics` (
  `id` bigint unsigned NOT NULL AUTO_INCREMENT,
  `barber_id` mediumint unsigned NOT NULL,
  `client_id` bigint DEFAULT NULL,
  `view_date` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `client_id` (`client_id`),
  KEY `idx_barber_date` (`barber_id`,`view_date`),
  CONSTRAINT `view_statistics_ibfk_1` FOREIGN KEY (`barber_id`) REFERENCES `barbers` (`id`) ON DELETE CASCADE,
  CONSTRAINT `view_statistics_ibfk_2` FOREIGN KEY (`client_id`) REFERENCES `users` (`telegram_id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `view_statistics`
--

LOCK TABLES `view_statistics` WRITE;
/*!40000 ALTER TABLE `view_statistics` DISABLE KEYS */;
/*!40000 ALTER TABLE `view_statistics` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping events for database 'barbersmap'
--

--
-- Dumping routines for database 'barbersmap'
--
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-08-02 20:53:56
