<?php
/**
 * addData.php
 * Endpoint to add temperature and humidity sensor readings to the database.
 * Supports both GET and POST parameters.
 */

header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    exit(0);
}

// Retrieve values from GET or POST
$temp = null;
$hum = null;

if (isset($_GET['temperature'])) {
    $temp = $_GET['temperature'];
} elseif (isset($_GET['temp'])) {
    $temp = $_GET['temp'];
} elseif (isset($_POST['temperature'])) {
    $temp = $_POST['temperature'];
} elseif (isset($_POST['temp'])) {
    $temp = $_POST['temp'];
}

if (isset($_GET['humidity'])) {
    $hum = $_GET['humidity'];
} elseif (isset($_GET['hum'])) {
    $hum = $_GET['hum'];
} elseif (isset($_POST['humidity'])) {
    $hum = $_POST['humidity'];
} elseif (isset($_POST['hum'])) {
    $hum = $_POST['hum'];
}

// Check if json raw input is provided (e.g. from fetch POST)
if ($temp === null || $hum === null) {
    $jsonInput = file_get_contents('php://input');
    if (!empty($jsonInput)) {
        $data = json_decode($jsonInput, true);
        if (isset($data['temperature'])) {
            $temp = $data['temperature'];
        } elseif (isset($data['temp'])) {
            $temp = $data['temp'];
        }
        if (isset($data['humidity'])) {
            $hum = $data['humidity'];
        } elseif (isset($data['hum'])) {
            $hum = $data['hum'];
        }
    }
}

if ($temp === null || $hum === null) {
    http_response_code(400);
    echo json_encode([
        'status' => 'error',
        'message' => 'Missing parameter: temperature or humidity.'
    ]);
    exit;
}

// Format values to decimal(4,1)
$temp = round(floatval($temp), 1);
$hum = round(floatval($hum), 1);

try {
    $db = new SQLite3('aiotdb.db');
    
    // Ensure table exists just in case
    $db->exec("CREATE TABLE IF NOT EXISTS sensors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        humidity REAL DEFAULT 0,
        temperature REAL DEFAULT 0,
        time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )");
    
    $stmt = $db->prepare('INSERT INTO sensors (temperature, humidity) VALUES (:temp, :hum)');
    $stmt->bindValue(':temp', $temp, SQLITE3_FLOAT);
    $stmt->bindValue(':hum', $hum, SQLITE3_FLOAT);
    
    $result = $stmt->execute();
    
    if ($result) {
        echo json_encode([
            'status' => 'success',
            'message' => 'Data logged successfully.',
            'data' => [
                'id' => $db->lastInsertRowID(),
                'temperature' => $temp,
                'humidity' => $hum,
                'time' => date('Y-m-d H:i:s')
            ]
        ]);
    } else {
        throw new Exception("Execution failed.");
    }
} catch (Exception $e) {
    http_response_code(500);
    echo json_encode([
        'status' => 'error',
        'message' => 'Database operation failed: ' . $e->getMessage()
    ]);
}
?>
