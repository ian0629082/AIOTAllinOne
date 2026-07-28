<?php
/**
 * init_db.php
 * Initializes the SQLite3 database and sets up the sensors table with triggers.
 */

header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');

try {
    $db = new SQLite3('aiotdb.db');
    
    // Create sensors table
    $tableQuery = "CREATE TABLE IF NOT EXISTS sensors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        humidity DECIMAL(4,1) DEFAULT 0,
        temperature DECIMAL(4,1) DEFAULT 0,
        time TIMESTAMP DEFAULT (datetime('now', 'localtime'))
    )";
    $db->exec($tableQuery);
    
    // Create trigger to automatically update the timestamp when a row is updated using local time
    $triggerQuery = "CREATE TRIGGER IF NOT EXISTS update_sensors_time 
                     AFTER UPDATE ON sensors
                     FOR EACH ROW
                     BEGIN
                         UPDATE sensors SET time = datetime('now', 'localtime') WHERE id = OLD.id;
                     END;";
    $db->exec($triggerQuery);

    echo json_encode([
        'status' => 'success',
        'message' => 'Database "aiotdb.db" and table "sensors" initialized successfully.'
    ]);
} catch (Exception $e) {
    http_response_code(500);
    echo json_encode([
        'status' => 'error',
        'message' => 'Database initialization failed: ' . $e->getMessage()
    ]);
}
?>
