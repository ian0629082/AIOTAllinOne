<?php
/**
 * getData.php
 * Endpoint to retrieve temperature and humidity sensor readings from the database.
 * Returns the latest 50 records in ascending order (chronological for Highcharts).
 */

header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    exit(0);
}

try {
    $db = new SQLite3('aiotdb.db');
    
    // Ensure table exists just in case
    $db->exec("CREATE TABLE IF NOT EXISTS sensors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        humidity REAL DEFAULT 0,
        temperature REAL DEFAULT 0,
        time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )");
    
    // Fetch latest 50 records, then sort by id ascending so they map correctly to a timeline chart
    $query = "SELECT * FROM (
        SELECT id, temperature, humidity, time FROM sensors ORDER BY id DESC LIMIT 50
    ) ORDER BY id ASC";
    
    $results = $db->query($query);
    
    $data = [];
    while ($row = $results->fetchArray(SQLITE3_ASSOC)) {
        $data[] = [
            'id' => (int)$row['id'],
            'temperature' => round((float)$row['temperature'], 1),
            'humidity' => round((float)$row['humidity'], 1),
            'time' => $row['time']
        ];
    }
    
    echo json_encode($data);
} catch (Exception $e) {
    http_response_code(500);
    echo json_encode([
        'status' => 'error',
        'message' => 'Database operation failed: ' . $e->getMessage()
    ]);
}
?>
