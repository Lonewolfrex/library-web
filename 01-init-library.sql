-- ============================================
-- Library Management System - Default Data
-- Auto-populated on PostgreSQL container start
-- ============================================

-- Wait for Django auth_user table (created by migrations)
DO $$
BEGIN
    PERFORM 1 FROM pg_tables WHERE tablename = 'auth_user';
EXCEPTION
    WHEN undefined_table THEN
        RAISE NOTICE 'Django auth_user table not found yet. Waiting...';
        RETURN;
END $$;

-- Create indexes first for performance
CREATE INDEX IF NOT EXISTS idx_transactions_user ON api_transaction (user_id);
CREATE INDEX IF NOT EXISTS idx_transactions_book ON api_transaction (book_id);
CREATE INDEX IF NOT EXISTS idx_transactions_type ON api_transaction (type);
CREATE INDEX IF NOT EXISTS idx_books_category ON api_book (category);
CREATE INDEX IF NOT EXISTS idx_books_stock ON api_book (stock_quantity) WHERE stock_quantity > 0;

-- ============================================
-- 1. SAMPLE USERS (after Django creates auth_user)
-- ============================================
-- These will be created by Django createsuperuser or fixtures later
-- Direct user creation waits for Django migrations

-- ============================================
-- 2. SAMPLE BOOKS (created after Django models)
-- ============================================
DO $$
BEGIN
    -- Check if Django has created the api_book table
    IF EXISTS (SELECT 1 FROM pg_tables WHERE tablename = 'api_book') THEN
        
        -- Popular Fiction Books
        INSERT INTO api_book (title, isbn, author, category, condition, price, stock_quantity, available, created_at)
        VALUES 
            ('To Kill a Mockingbird', '9780446310789', 'Harper Lee', 'Fiction', 'New', 12.99, 15, true, NOW()),
            ('1984', '9780451524935', 'George Orwell', 'Dystopian', 'Used', 9.99, 8, true, NOW()),
            ('Pride and Prejudice', '9780141439518', 'Jane Austen', 'Romance', 'New', 11.50, 12, true, NOW()),

            -- Tech/Programming Books
            ('Clean Code', '9780132350884', 'Robert C. Martin', 'Programming', 'New', 45.00, 5, true, NOW()),
            ('Python Crash Course', '9781593279288', 'Eric Matthes', 'Python', 'Used', 28.99, 3, true, NOW()),
            ('Docker Deep Dive', '9781521822805', 'Nigel Poulton', 'DevOps', 'New', 39.99, 7, true, NOW()),

            -- Cybersecurity Books
            ('Hacking: The Art of Exploitation', '9781593271442', 'Jon Erickson', 'Cybersecurity', 'New', 49.99, 4, true, NOW()),
            ('The Web Application Hacker''s Handbook', '9781118026472', 'Dafydd Stuttard', 'Security', 'Used', 55.00, 2, true, NOW()),

            -- Bulk Donation Books
            ('The Great Gatsby', '9780743273565', 'F. Scott Fitzgerald', 'Classics', 'Used', 8.50, 25, true, NOW()),
            ('Animal Farm', '9780451526342', 'George Orwell', 'Political', 'Used', 7.99, 20, true, NOW())
        ON CONFLICT (isbn) DO NOTHING;

        RAISE NOTICE '✅ Inserted 10 sample books into api_book table';
        
    ELSE
        RAISE NOTICE '⚠️  api_book table not found yet. Books will be inserted after Django migrations.';
    END IF;
END $$;

-- ============================================
-- 3. SAMPLE TRANSACTIONS (after books exist)
-- ============================================
DO $$
DECLARE
    book_count INTEGER;
BEGIN
    -- Check if tables exist and have data
    SELECT COUNT(*) INTO book_count FROM pg_tables t 
    WHERE t.tablename IN ('api_book', 'api_renttransaction', 'api_selltransaction', 'api_buytransaction', 'api_exchangetransaction', 'api_donatetransaction', 'auth_user');
    
    IF book_count >= 5 THEN  -- Ensure tables exist
        
        -- Sample Rent Transaction
        INSERT INTO api_renttransaction (user_id, book_id, type, quantity, total_amount, status, timestamp, due_date, late_fee)
        SELECT 
            1 as user_id,  -- Assuming Django superuser ID=1
            id as book_id, 
            'rent', 1, 12.99, 'completed', NOW() - INTERVAL '5 days', NOW() + INTERVAL '14 days', 0.00
        FROM api_book WHERE isbn = '9780446310789'
        ON CONFLICT DO NOTHING;

        -- Sample Buy Transaction  
        INSERT INTO api_buytransaction (user_id, book_id, type, quantity, total_amount, status, timestamp, purchase_price, delivery_address)
        SELECT 
            1, id, 'buy', 1, 45.00, 'completed', NOW() - INTERVAL '2 days', 45.00, '123 Main St, Bengaluru'
        FROM api_book WHERE isbn = '9780132350884'
        ON CONFLICT DO NOTHING;

        -- Sample Donate Transaction (Bulk)
        INSERT INTO api_donatetranaction (user_id, book_id, type, quantity, total_amount, status, timestamp, donation_value, bulk_donation, tax_receipt_requested)
        SELECT 
            1, id, 'donate', 10, 85.00, 'completed', NOW() - INTERVAL '1 day', 85.00, true, true
        FROM api_book WHERE isbn = '9780743273565'
        ON CONFLICT DO NOTHING;

        RAISE NOTICE '✅ Inserted sample transactions (rent/buy/donate)';
        
    ELSE
        RAISE NOTICE '⚠️  Transaction tables not ready. Data will populate after Django migrations.';
    END IF;
END $$;

-- ============================================
-- 4. STORED PROCEDURE FOR FUTURE USE
-- ============================================
CREATE OR REPLACE FUNCTION refresh_library_stats()
RETURNS TABLE (
    total_books INTEGER,
    available_books INTEGER,
    total_transactions INTEGER,
    rent_count INTEGER,
    donate_count INTEGER
) AS $$
BEGIN
    RETURN QUERY
    SELECT 
        (SELECT COUNT(*) FROM api_book),
        (SELECT COUNT(*) FROM api_book WHERE available = true AND stock_quantity > 0),
        (SELECT COUNT(*) FROM api_transaction),
        (SELECT COUNT(*) FROM api_renttransaction),
        (SELECT COUNT(*) FROM api_donificatetransaction);
END;
$$ LANGUAGE plpgsql;

-- ============================================
-- 5. SAMPLE USERS VIEW (for Django sync)
-- ============================================
CREATE OR REPLACE VIEW library_user_stats AS
SELECT 
    u.id,
    u.username,
    COUNT(rt.id) as rent_count,
    COUNT(dt.id) as donate_count,
    COUNT(bt.id) as buy_count
FROM auth_user u
LEFT JOIN api_renttransaction rt ON u.id = rt.user_id
LEFT JOIN api_donificatetransaction dt ON u.id = dt.user_id  
LEFT JOIN api_buytransaction bt ON u.id = bt.user_id
GROUP BY u.id, u.username;

-- ============================================
-- SUCCESS MESSAGE
-- ============================================
RAISE NOTICE '🎉 Library Management Database initialized successfully!';
RAISE NOTICE '📚 Tables ready: api_book, api_*transaction tables with indexes';
RAISE NOTICE '🔄 Run Django migrations next: docker compose exec library-web python manage.py migrate';
RAISE NOTICE '👤 Create superuser: docker compose exec library-web python manage.py createsuperuser';
