-- =============================================================================
-- PlantKart Sample Data (MySQL)
-- Database: plantkart_sql
-- Academic Mini-Project: Advanced Database Technology (ADBT)
-- =============================================================================

USE plantkart_sql;

-- -----------------------------------------------------------------------------
-- 1. Insert Categories (5 records)
-- -----------------------------------------------------------------------------
INSERT INTO categories (category_id, category_name, description) VALUES
(1, 'Indoor Plants', 'Lush foliage and shade-tolerant plants ideal for living rooms, offices, and bedrooms.'),
(2, 'Outdoor & Garden Plants', 'Sun-loving shrubs, trees, and hardy perennials for balconies, patios, and lawns.'),
(3, 'Flowering Plants', 'Vibrant ornamental flowering plants that bring fragrance and color into spaces.'),
(4, 'Succulents & Cacti', 'Drought-tolerant, low-maintenance succulent varieties that store water in thick leaves.'),
(5, 'Gardening Tools & Supplies', 'Premium potting mixes, pruners, organic fertilizers, and watering tools.');

-- -----------------------------------------------------------------------------
-- 2. Insert Customers (10 records)
-- All customers have password: 'password123'
-- -----------------------------------------------------------------------------
INSERT INTO customers (customer_id, name, email, password_hash, phone, address, created_at) VALUES
(1, 'Aarav Sharma', 'aarav.sharma@example.com', 'scrypt:32768:8:1$EZx7jKYNP51DGOBx$99b612551c9551031ce1c9ecf5595b15eaec1b78c145acf425b1f11bf121aaf44640b9d074cc7c5531934e8490e422ef60b6acceec3585defe1d05cc4b68d7f5', '+91 9876543210', 'Flat 402, Green Meadows Apt, Indiranagar, Bengaluru - 560038', '2026-07-01 10:15:00'),
(2, 'Priya Patel', 'priya.patel@example.com', 'scrypt:32768:8:1$EZx7jKYNP51DGOBx$99b612551c9551031ce1c9ecf5595b15eaec1b78c145acf425b1f11bf121aaf44640b9d074cc7c5531934e8490e422ef60b6acceec3585defe1d05cc4b68d7f5', '+91 9823456781', '12, Sunrise Residency, SG Highway, Ahmedabad - 380054', '2026-07-03 11:30:00'),
(3, 'Rohan Verma', 'rohan.verma@example.com', 'scrypt:32768:8:1$EZx7jKYNP51DGOBx$99b612551c9551031ce1c9ecf5595b15eaec1b78c145acf425b1f11bf121aaf44640b9d074cc7c5531934e8490e422ef60b6acceec3585defe1d05cc4b68d7f5', '+91 9711223344', 'Plot 88, Sector 45, Gurugram, Haryana - 122003', '2026-07-05 14:20:00'),
(4, 'Ananya Iyer', 'ananya.iyer@example.com', 'scrypt:32768:8:1$EZx7jKYNP51DGOBx$99b612551c9551031ce1c9ecf5595b15eaec1b78c145acf425b1f11bf121aaf44640b9d074cc7c5531934e8490e422ef60b6acceec3585defe1d05cc4b68d7f5', '+91 9845112233', 'Villa 14, Palm Grove, Adyar, Chennai - 600020', '2026-07-10 09:45:00'),
(5, 'Vikram Deshmukh', 'vikram.d@example.com', 'scrypt:32768:8:1$EZx7jKYNP51DGOBx$99b612551c9551031ce1c9ecf5595b15eaec1b78c145acf425b1f11bf121aaf44640b9d074cc7c5531934e8490e422ef60b6acceec3585defe1d05cc4b68d7f5', '+91 9988776655', '301 Emerald Heights, Baner Road, Pune - 411045', '2026-07-12 16:10:00'),
(6, 'Sneha Mukherjee', 'sneha.m@example.com', 'scrypt:32768:8:1$EZx7jKYNP51DGOBx$99b612551c9551031ce1c9ecf5595b15eaec1b78c145acf425b1f11bf121aaf44640b9d074cc7c5531934e8490e422ef60b6acceec3585defe1d05cc4b68d7f5', '+91 9433123456', '54/2 Lake Gardens, South Kolkata, Kolkata - 700045', '2026-07-15 12:00:00'),
(7, 'Aditya Rao', 'aditya.rao@example.com', 'scrypt:32768:8:1$EZx7jKYNP51DGOBx$99b612551c9551031ce1c9ecf5595b15eaec1b78c145acf425b1f11bf121aaf44640b9d074cc7c5531934e8490e422ef60b6acceec3585defe1d05cc4b68d7f5', '+91 9848098765', 'H.No 3-6-102, Himayatnagar, Hyderabad - 500029', '2026-07-20 18:30:00'),
(8, 'Kavita Menon', 'kavita.m@example.com', 'scrypt:32768:8:1$EZx7jKYNP51DGOBx$99b612551c9551031ce1c9ecf5595b15eaec1b78c145acf425b1f11bf121aaf44640b9d074cc7c5531934e8490e422ef60b6acceec3585defe1d05cc4b68d7f5', '+91 9447112233', 'Kadamba Nilayam, Panampilly Nagar, Kochi - 682036', '2026-07-22 15:40:00'),
(9, 'Manish Kapoor', 'manish.k@example.com', 'scrypt:32768:8:1$EZx7jKYNP51DGOBx$99b612551c9551031ce1c9ecf5595b15eaec1b78c145acf425b1f11bf121aaf44640b9d074cc7c5531934e8490e422ef60b6acceec3585defe1d05cc4b68d7f5', '+91 9811224466', 'C-12 South Extension Part II, New Delhi - 110049', '2026-07-25 13:15:00'),
(10, 'Tanvi Joshi', 'tanvi.j@example.com', 'scrypt:32768:8:1$EZx7jKYNP51DGOBx$99b612551c9551031ce1c9ecf5595b15eaec1b78c145acf425b1f11bf121aaf44640b9d074cc7c5531934e8490e422ef60b6acceec3585defe1d05cc4b68d7f5', '+91 9820011223', 'A-502 Sea Breeze Towers, Prabhadevi, Mumbai - 400025', '2026-07-28 17:05:00');

-- -----------------------------------------------------------------------------
-- 3. Insert Products (55 records)
-- Matching IDs 101 to 155 linking to MongoDB plant_details
-- -----------------------------------------------------------------------------
INSERT INTO products (product_id, category_id, product_name, price, stock, status, created_at) VALUES
(101, 1, 'Monstera Deliciosa (Swiss Cheese Plant)', 699.00, 25, 'in_stock', '2026-07-01 09:00:00'),
(102, 1, 'Snake Plant (Sansevieria Trifasciata)', 449.00, 40, 'in_stock', '2026-07-01 09:10:00'),
(103, 1, 'Fiddle Leaf Fig (Ficus Lyrata)', 1299.00, 12, 'in_stock', '2026-07-01 09:20:00'),
(104, 3, 'Peace Lily (Spathiphyllum)', 499.00, 18, 'in_stock', '2026-07-01 09:30:00'),
(105, 1, 'Areca Palm Air Purifier', 599.00, 30, 'in_stock', '2026-07-01 09:40:00'),
(106, 1, 'Golden Pothos (Devil''s Ivy Money Plant)', 299.00, 50, 'in_stock', '2026-07-01 09:50:00'),
(107, 4, 'Jade Plant (Crassula Ovata Good Luck)', 399.00, 35, 'in_stock', '2026-07-01 10:00:00'),
(108, 4, 'Aloe Vera Medicinal Plant', 249.00, 45, 'in_stock', '2026-07-01 10:10:00'),
(109, 3, 'Arabian Jasmine (Mogra Fragrant)', 349.00, 20, 'in_stock', '2026-07-01 10:20:00'),
(110, 3, 'Bougainvillea Royal Pink', 429.00, 15, 'in_stock', '2026-07-01 10:30:00'),
(111, 2, 'Song of India (Dracaena Reflexa)', 549.00, 8, 'low_stock', '2026-07-01 10:40:00'),
(112, 2, 'Boston Fern (Nephrolepis Exaltata)', 379.00, 22, 'in_stock', '2026-07-01 10:50:00'),
(113, 1, 'Spider Plant (Chlorophytum Comosum)', 279.00, 28, 'in_stock', '2026-07-01 11:00:00'),
(114, 5, 'Heavy Duty Ergonomic Pruning Shears', 649.00, 15, 'in_stock', '2026-07-01 11:10:00'),
(115, 5, 'Enriched Organic Potting Soil Mix (5 Kg)', 399.00, 60, 'in_stock', '2026-07-01 11:20:00'),
(116, 1, 'ZZ Plant (Zamioculcas Zamiifolia)', 599.00, 32, 'in_stock', '2026-07-02 09:00:00'),
(117, 1, 'Calathea Peacock Plant (Makoyana)', 649.00, 20, 'in_stock', '2026-07-02 09:15:00'),
(118, 1, 'Rubber Plant Burgundy (Ficus Elastica)', 799.00, 25, 'in_stock', '2026-07-02 09:30:00'),
(119, 3, 'Anthurium Red Flamingo Flower', 699.00, 18, 'in_stock', '2026-07-02 09:45:00'),
(120, 3, 'French Lavender Aromatic Herb', 449.00, 22, 'in_stock', '2026-07-02 10:00:00'),
(121, 4, 'String of Pearls Cascading Succulent', 399.00, 26, 'in_stock', '2026-07-02 10:15:00'),
(122, 4, 'Haworthia Zebra Succulent', 299.00, 35, 'in_stock', '2026-07-02 10:30:00'),
(123, 2, 'Rama Tulsi (Holy Basil Holy Plant)', 199.00, 40, 'in_stock', '2026-07-02 10:45:00'),
(124, 2, 'Neem Tree Medicinal Sapling', 299.00, 25, 'in_stock', '2026-07-02 11:00:00'),
(125, 1, 'Japanese Pachira Money Tree Bonsai', 899.00, 14, 'in_stock', '2026-07-02 11:15:00'),
(126, 1, 'Cast Iron Plant (Indestructible Shade)', 549.00, 19, 'in_stock', '2026-07-02 11:30:00'),
(127, 1, 'English Ivy Climbing Foliage', 349.00, 30, 'in_stock', '2026-07-02 11:45:00'),
(128, 5, 'Pure Cold-Pressed Neem Oil Spray (500ml)', 349.00, 45, 'in_stock', '2026-07-02 12:00:00'),
(129, 5, 'Ceramic Self-Watering Modern Planter', 499.00, 28, 'in_stock', '2026-07-02 12:15:00'),
(130, 5, '3-in-1 Soil Moisture & pH Tester Meter', 599.00, 20, 'in_stock', '2026-07-02 12:30:00'),
(131, 1, 'Aglaonema Red Valentine Chinese Evergreen', 699.00, 22, 'in_stock', '2026-07-03 09:00:00'),
(132, 1, 'Philodendron Birkin Variegated White Pinstripe', 599.00, 25, 'in_stock', '2026-07-03 09:15:00'),
(133, 1, 'Bird of Paradise (Strelitzia Reginae)', 999.00, 15, 'in_stock', '2026-07-03 09:30:00'),
(134, 4, 'Hoya Kerrii Heart Succulent (Sweetheart Plant)', 349.00, 30, 'in_stock', '2026-07-03 09:45:00'),
(135, 4, 'Desert Rose (Adenium Obesum Bonsai)', 749.00, 18, 'in_stock', '2026-07-03 10:00:00'),
(136, 3, 'Hibiscus Red Tropical Bloomer (Gudhal)', 299.00, 35, 'in_stock', '2026-07-03 10:15:00'),
(137, 3, 'Madagascar Jasmine White Climber (Stephanotis)', 499.00, 16, 'in_stock', '2026-07-03 10:30:00'),
(138, 3, 'Night Blooming Jasmine (Raat Ki Rani)', 349.00, 24, 'in_stock', '2026-07-03 10:45:00'),
(139, 2, 'Japanese Red Maple Bonsai Sapling', 1199.00, 10, 'in_stock', '2026-07-03 11:00:00'),
(140, 2, 'Curry Leaf Culinary Herb (Kadi Patta)', 189.00, 45, 'in_stock', '2026-07-03 11:15:00'),
(141, 2, 'Lemongrass Aromatic Herbal Grass', 219.00, 38, 'in_stock', '2026-07-03 11:30:00'),
(142, 1, 'Pachira Aquatica Braided Money Tree', 849.00, 15, 'in_stock', '2026-07-03 11:45:00'),
(143, 1, 'Alocasia Polly African Mask Elephant Ear', 599.00, 20, 'in_stock', '2026-07-03 12:00:00'),
(144, 1, 'Syngonium Neon Pink Arrowhead Vine', 329.00, 32, 'in_stock', '2026-07-03 12:15:00'),
(145, 2, 'Croton Petra Multi-Color Tropical Shrub', 449.00, 28, 'in_stock', '2026-07-03 12:30:00'),
(146, 4, 'Echeveria Elegans Rose Succulent', 249.00, 40, 'in_stock', '2026-07-03 12:45:00'),
(147, 4, 'Moon Cactus Grafted Neon Ruby', 299.00, 35, 'in_stock', '2026-07-03 13:00:00'),
(148, 1, 'Tillandsia Ionantha Air Plant (No Soil Required)', 279.00, 45, 'in_stock', '2026-07-03 13:15:00'),
(149, 3, 'African Marigold Golden Orange (Genda)', 149.00, 50, 'in_stock', '2026-07-03 13:30:00'),
(150, 3, 'Damask Fragrant Pink Rose Bush', 399.00, 25, 'in_stock', '2026-07-03 13:45:00'),
(151, 5, 'Vintage Solid Brass Plant Water Mister (300ml)', 499.00, 30, 'in_stock', '2026-07-03 14:00:00'),
(152, 5, 'Organic Enriched Vermicompost Fertilizer (5 Kg)', 299.00, 70, 'in_stock', '2026-07-03 14:15:00'),
(153, 5, 'Natural Coco Coir Plant Support Pole (3 Feet)', 249.00, 40, 'in_stock', '2026-07-03 14:30:00'),
(154, 5, 'Stainless Steel Garden Hand Trowel & Weeder Set', 549.00, 25, 'in_stock', '2026-07-03 14:45:00'),
(155, 5, 'Full Spectrum LED Clip-on Plant Grow Light', 899.00, 18, 'in_stock', '2026-07-03 15:00:00');

-- -----------------------------------------------------------------------------
-- 4. Insert Inventory Records (55 records)
-- -----------------------------------------------------------------------------
INSERT INTO inventory (product_id, quantity_available, last_updated) VALUES
(101, 25, '2026-08-01 08:00:00'),
(102, 40, '2026-08-01 08:00:00'),
(103, 12, '2026-08-01 08:00:00'),
(104, 18, '2026-08-01 08:00:00'),
(105, 30, '2026-08-01 08:00:00'),
(106, 50, '2026-08-01 08:00:00'),
(107, 35, '2026-08-01 08:00:00'),
(108, 45, '2026-08-01 08:00:00'),
(109, 20, '2026-08-01 08:00:00'),
(110, 15, '2026-08-01 08:00:00'),
(111, 8, '2026-08-01 08:00:00'),
(112, 22, '2026-08-01 08:00:00'),
(113, 28, '2026-08-01 08:00:00'),
(114, 15, '2026-08-01 08:00:00'),
(115, 60, '2026-08-01 08:00:00'),
(116, 32, '2026-08-01 08:00:00'),
(117, 20, '2026-08-01 08:00:00'),
(118, 25, '2026-08-01 08:00:00'),
(119, 18, '2026-08-01 08:00:00'),
(120, 22, '2026-08-01 08:00:00'),
(121, 26, '2026-08-01 08:00:00'),
(122, 35, '2026-08-01 08:00:00'),
(123, 40, '2026-08-01 08:00:00'),
(124, 25, '2026-08-01 08:00:00'),
(125, 14, '2026-08-01 08:00:00'),
(126, 19, '2026-08-01 08:00:00'),
(127, 30, '2026-08-01 08:00:00'),
(128, 45, '2026-08-01 08:00:00'),
(129, 28, '2026-08-01 08:00:00'),
(130, 20, '2026-08-01 08:00:00'),
(131, 22, '2026-08-01 08:00:00'),
(132, 25, '2026-08-01 08:00:00'),
(133, 15, '2026-08-01 08:00:00'),
(134, 30, '2026-08-01 08:00:00'),
(135, 18, '2026-08-01 08:00:00'),
(136, 35, '2026-08-01 08:00:00'),
(137, 16, '2026-08-01 08:00:00'),
(138, 24, '2026-08-01 08:00:00'),
(139, 10, '2026-08-01 08:00:00'),
(140, 45, '2026-08-01 08:00:00'),
(141, 38, '2026-08-01 08:00:00'),
(142, 15, '2026-08-01 08:00:00'),
(143, 20, '2026-08-01 08:00:00'),
(144, 32, '2026-08-01 08:00:00'),
(145, 28, '2026-08-01 08:00:00'),
(146, 40, '2026-08-01 08:00:00'),
(147, 35, '2026-08-01 08:00:00'),
(148, 45, '2026-08-01 08:00:00'),
(149, 50, '2026-08-01 08:00:00'),
(150, 25, '2026-08-01 08:00:00'),
(151, 30, '2026-08-01 08:00:00'),
(152, 70, '2026-08-01 08:00:00'),
(153, 40, '2026-08-01 08:00:00'),
(154, 25, '2026-08-01 08:00:00'),
(155, 18, '2026-08-01 08:00:00');

-- -----------------------------------------------------------------------------
-- 5. Insert Orders (10 records)
-- -----------------------------------------------------------------------------
INSERT INTO orders (order_id, customer_id, order_date, total_amount, order_status, shipping_address) VALUES
(1001, 1, '2026-08-02 14:15:00', 1148.00, 'delivered', 'Flat 402, Green Meadows Apt, Indiranagar, Bengaluru - 560038'),
(1002, 2, '2026-08-03 10:30:00', 848.00, 'delivered', '12, Sunrise Residency, SG Highway, Ahmedabad - 380054'),
(1003, 3, '2026-08-04 16:45:00', 1299.00, 'delivered', 'Plot 88, Sector 45, Gurugram, Haryana - 122003'),
(1004, 4, '2026-08-05 11:20:00', 1048.00, 'shipped', 'Villa 14, Palm Grove, Adyar, Chennai - 600020'),
(1005, 5, '2026-08-06 18:00:00', 698.00, 'shipped', '301 Emerald Heights, Baner Road, Pune - 411045'),
(1006, 6, '2026-08-07 13:10:00', 748.00, 'confirmed', '54/2 Lake Gardens, South Kolkata, Kolkata - 700045'),
(1007, 7, '2026-08-08 15:25:00', 1048.00, 'confirmed', 'H.No 3-6-102, Himayatnagar, Hyderabad - 500029'),
(1008, 8, '2026-08-09 09:50:00', 998.00, 'pending', 'Kadamba Nilayam, Panampilly Nagar, Kochi - 682036'),
(1009, 9, '2026-08-10 12:40:00', 1048.00, 'pending', 'C-12 South Extension Part II, New Delhi - 110049'),
(1010, 10, '2026-08-11 17:15:00', 1347.00, 'pending', 'A-502 Sea Breeze Towers, Prabhadevi, Mumbai - 400025');

-- -----------------------------------------------------------------------------
-- 6. Insert Order Items
-- -----------------------------------------------------------------------------
INSERT INTO order_items (order_item_id, order_id, product_id, quantity, price, subtotal) VALUES
(1, 1001, 101, 1, 699.00, 699.00),
(2, 1001, 102, 1, 449.00, 449.00),
(3, 1002, 107, 1, 399.00, 399.00),
(4, 1002, 102, 1, 449.00, 449.00),
(5, 1003, 103, 1, 1299.00, 1299.00),
(6, 1004, 104, 1, 499.00, 499.00),
(7, 1004, 111, 1, 549.00, 549.00),
(8, 1005, 106, 1, 299.00, 299.00),
(9, 1005, 115, 1, 399.00, 399.00),
(10, 1006, 108, 1, 249.00, 249.00),
(11, 1006, 104, 1, 499.00, 499.00),
(12, 1007, 114, 1, 649.00, 649.00),
(13, 1007, 115, 1, 399.00, 399.00),
(14, 1008, 105, 1, 599.00, 599.00),
(15, 1008, 115, 1, 399.00, 399.00),
(16, 1009, 109, 1, 349.00, 349.00),
(17, 1009, 101, 1, 699.00, 699.00),
(18, 1010, 101, 1, 699.00, 699.00),
(19, 1010, 110, 1, 429.00, 429.00),
(20, 1010, 108, 1, 249.00, 249.00);

-- -----------------------------------------------------------------------------
-- 7. Insert Payments (10 records)
-- -----------------------------------------------------------------------------
INSERT INTO payments (payment_id, order_id, payment_date, amount, payment_method, payment_status, transaction_ref) VALUES
(1, 1001, '2026-08-02 14:16:00', 1148.00, 'upi', 'completed', 'UPI-TXN-20260802-99101'),
(2, 1002, '2026-08-03 10:31:00', 848.00, 'card', 'completed', 'CARD-TXN-20260803-88202'),
(3, 1003, '2026-08-04 16:46:00', 1299.00, 'net_banking', 'completed', 'NB-TXN-20260804-77303'),
(4, 1004, '2026-08-05 11:22:00', 1048.00, 'upi', 'completed', 'UPI-TXN-20260805-66404'),
(5, 1005, '2026-08-06 18:02:00', 698.00, 'card', 'completed', 'CARD-TXN-20260806-55505'),
(6, 1006, '2026-08-07 13:12:00', 748.00, 'upi', 'completed', 'UPI-TXN-20260807-44606'),
(7, 1007, '2026-08-08 15:27:00', 1048.00, 'card', 'completed', 'CARD-TXN-20260808-33707'),
(8, 1008, '2026-08-09 09:52:00', 998.00, 'cod', 'pending', 'COD-REF-20260809-22808'),
(9, 1009, '2026-08-10 12:42:00', 1048.00, 'upi', 'pending', 'UPI-TXN-20260810-11909'),
(10, 1010, '2026-08-11 17:16:00', 1347.00, 'cod', 'pending', 'COD-REF-20260811-00010');
