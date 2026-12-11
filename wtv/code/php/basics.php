<?php
// basics.php - PHP language basics (run: php basics.php)
$name = "Riya";  $cgpa = 9.1;  $passed = true;            // variables start with $
echo "Hello, $name! CGPA: $cgpa\n";                       // double quotes expand variables
echo 'Single quotes: $name stays as it is' . "\n";

$marks = [78, 91, 85];                                    // indexed array
$student = ["name" => "Riya", "branch" => "CSE"];         // associative array
$marks[] = 88;                                            // append
echo "Marks: " . implode(", ", $marks) . "  avg = " . array_sum($marks) / count($marks) . "\n";
foreach ($student as $key => $value) echo "$key => $value\n";

function grade(float $m): string {                       // function with types
    return match (true) {                                 // match: PHP 8
        $m >= 90 => "O", $m >= 80 => "A+", $m >= 70 => "A", default => "B",
    };
}
foreach ($marks as $m) echo "$m -> " . grade($m) . "  ";
echo "\n" . strtoupper("web tech") . " | " . strlen("PHP") . " | ";
echo str_replace("Java", "PHP", "I like Java") . "\n";
echo "5 == '5': " . var_export(5 == "5", true);
echo ",  5 === '5': " . var_export(5 === "5", true) . "\n";
