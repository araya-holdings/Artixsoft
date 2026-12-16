<?php
// Contact form handler for artixsoft.com (Hostinger, PHP).
// Enquiries go to reception@artixsoft.com (an alias of hello@). To change it without editing this file,
// put ../private/artixsoft-contact.php beside public_html returning ['to' => ..., 'from' => ...].
header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');

function out($ok, $error = null, $code = 200) {
    http_response_code($code);
    echo json_encode($ok ? ['ok' => true] : ['ok' => false, 'error' => $error]);
    exit;
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(false, 'Please use the form.', 405);

// Same-site posts only
$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
if ($origin !== '' && !preg_match('~^https://(www\.)?artixsoft\.com$~', $origin)) out(false, 'Please use the form on artixsoft.com.', 403);

// Honeypot: bots fill the hidden field. Pretend success.
if (!empty($_POST['website'])) out(true);

// Optional override outside public_html; otherwise the defaults below are used.
$cfgFile = dirname(__DIR__) . '/private/artixsoft-contact.php';
$cfg = is_file($cfgFile) ? (require $cfgFile) : ['to' => 'reception@artixsoft.com', 'from' => 'hello@artixsoft.com'];
$to = $cfg['to'] ?? '';
$from = $cfg['from'] ?? 'no-reply@artixsoft.com';
if (!filter_var($to, FILTER_VALIDATE_EMAIL)) out(false, 'Sorry, the form is not set up yet. Please try again later.', 500);

// Simple rate limit: 5 enquiries per hour per address
$ip = $_SERVER['REMOTE_ADDR'] ?? 'unknown';
$bucket = sys_get_temp_dir() . '/axs_' . hash('sha256', $ip . __FILE__);
$now = time();
$hits = array_filter(is_file($bucket) ? (json_decode((string)file_get_contents($bucket), true) ?: []) : [], fn($t) => $t > $now - 3600);
if (count($hits) >= 5) out(false, 'Too many messages. Please try again in an hour.', 429);
$hits[] = $now;
file_put_contents($bucket, json_encode(array_values($hits)), LOCK_EX);

function field($k, $max) {
    $v = trim((string)($_POST[$k] ?? ''));
    $v = str_replace(["\r", "\0"], '', $v);
    return mb_substr($v, 0, $max);
}
$name = field('name', 100);
$business = field('business', 120);
$email = field('email', 160);
$phone = field('phone', 40);
$message = field('message', 4000);
$topics = ['website' => 'A new website', 'portal' => 'A business portal or system', 'automation' => 'Workflows and automation',
           'app' => 'A mobile app', 'fdc-demo' => 'An FDC Portal demo', 'other' => 'Something else'];
$topic = $topics[$_POST['topic'] ?? ''] ?? 'Something else';

if ($name === '' || $message === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    out(false, 'Please fill in your name, a valid email and a short message.', 422);
}
// No line breaks in anything that goes into a header
foreach ([$name, $email] as $h) if (preg_match('/[\n\r]/', $h)) out(false, 'Please check your details.', 422);

$subject = 'New enquiry: ' . $topic . ' from ' . $name;
$body = "New enquiry from artixsoft.com\n\n"
      . "Name: $name\nBusiness: " . ($business ?: '-') . "\nEmail: $email\nPhone: " . ($phone ?: '-') . "\nNeeds: $topic\n\n"
      . "Message:\n$message\n";
$headers = [
    'From: Artixsoft website <' . $from . '>',
    'Reply-To: ' . $email,
    'Content-Type: text/plain; charset=UTF-8',
];
$sent = mail($to, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, implode("\r\n", $headers), '-f' . $from);
$sent ? out(true) : out(false, 'Sorry, your message could not be sent. Please try again.', 500);
