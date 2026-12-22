# backend/notes/management/commands/content/mathematics.py
# Complete Kenyan Secondary Mathematics curriculum (Forms 1-4)
# Each sub-concept is its own StudyNote so students see them individually.

def _n(title, intro, objectives, content, summary, qs):
    return {
        "title": title,
        "introduction": intro,
        "objectives": objectives,
        "content": content,
        "summary": summary,
        "questions": qs,
    }


SUBJECT = {
    "name": "Mathematics",
    "icon": "📐",
    "description": "Number, algebra, geometry, trigonometry, calculus and statistics for Kenyan secondary school (Forms 1-4).",
    "topics": [
        # ================================================================
        # FORM 1
        # ================================================================
        {
            "title": "Form 1 - Numbers and Operations",
            "subtopics": [
                {
                    "title": "Natural Numbers",
                    "notes": [
                        _n(
                            "Place Value and Total Value",
                            "Every digit in a number has a place value and a total value.",
                            "Identify place value and total value of digits in large numbers.",
                            "PLACE VALUE CHART (4 738 215):\n"
                            "Millions | Hundred-thousands | Ten-thousands | Thousands | Hundreds | Tens | Ones\n"
                            "   4     |        7          |      3        |     8     |    2     |  1   |  5\n\n"
                            "Total value = digit × place value.\n"
                            "In 4 738 215, digit 7 has place value 100 000 and total value 700 000.",
                            "Place value gives position; total value = digit × place value.",
                            [("Total value of 6 in 5 604 321?", "6 000 000"),
                             ("Total value of 3 in 3 482?", "3 000")],
                        ),
                        _n(
                            "Reading and Writing Large Numbers",
                            "Large numbers are read in groups of three digits from the right.",
                            "Read and write large numbers in words and figures.",
                            "4 738 215 is read 'four million, seven hundred thirty-eight thousand, two hundred fifteen'.\n"
                            "Write 'two million, five hundred thousand' as 2 500 000.",
                            "Group by threes from the right; read in millions, thousands, ones.",
                            [("Write 2 076 004 in words.", "Two million, seventy-six thousand and four"),
                             ("Write 'nine million four hundred' in figures.", "9 000 400")],
                        ),
                        _n(
                            "Rounding Off Numbers",
                            "Rounding changes a number to the nearest given place value.",
                            "Round numbers to given place values.",
                            "Look at the digit to the right of the target place.\n"
                            "If ≥ 5, round up; otherwise keep.\n"
                            "4 738 215 to nearest thousand = 4 738 000 (hundreds digit 2 < 5).\n"
                            "48 372 to nearest hundred = 48 400 (tens digit 7 ≥ 5).",
                            "Check the next digit; ≥ 5 round up.",
                            [("Round 7 865 to nearest hundred.", "7 900"),
                             ("Round 63 412 to nearest thousand.", "63 000")],
                        ),
                        _n(
                            "Odd, Even, Prime and Composite Numbers",
                            "Numbers are classified as odd/even and prime/composite.",
                            "Distinguish odd/even and prime/composite numbers.",
                            "Even numbers end in 0,2,4,6,8; odd end in 1,3,5,7,9.\n"
                            "Prime numbers have exactly two factors: 2, 3, 5, 7, 11, 13, ...\n"
                            "Composite numbers have more than two factors: 4, 6, 8, 9, 10, ...\n"
                            "1 is neither prime nor composite.",
                            "Prime = exactly two factors; composite = more than two.",
                            [("Is 91 prime or composite?", "Composite (7 × 13)"),
                             ("Is 2 prime?", "Yes")],
                        ),
                        _n(
                            "Basic Operations and Word Problems",
                            "The four basic operations follow BODMAS.",
                            "Apply BODMAS and solve word problems involving natural numbers.",
                            "BODMAS: Brackets, Of, Division, Multiplication, Addition, Subtraction.\n"
                            "Example: 12 + 3 × 5 = 12 + 15 = 27.\n"
                            "Word problem: 24 cartons hold 12 bottles each → total = 24 × 12 = 288 bottles.",
                            "Follow BODMAS; identify operations in word problems.",
                            [("Evaluate 20 − 4 × 3.", "8"),
                             ("A shop sold 35 books at KSh 250 each. Total?", "KSh 8 750")],
                        ),
                        _n(
                            "Number Lines and Operations",
                            "A number line shows natural numbers, integers and their order.",
                            "Represent numbers and operations on a number line.",
                            "Number line: 0, 1, 2, 3, ...\n"
                            "Moving right adds; moving left subtracts.\n"
                            "Example: 5 + 3 = 8 (move 3 steps right from 5).\n"
                            "Example: 8 − 5 = 3 (move 5 steps left from 8).",
                            "Number line shows order and direction of operations.",
                            [("Use a number line: 4 + 6?", "10"),
                             ("Use a number line: 9 − 7?", "2")],
                        ),
                    ],
                },
                {
                    "title": "Factors",
                    "notes": [
                        _n(
                            "Factors and Prime Factors",
                            "A factor divides a number exactly; a prime factor is a factor that is prime.",
                            "Find factors and prime factors of numbers.",
                            "Factors of 12: 1, 2, 3, 4, 6, 12.\n"
                            "Prime factors of 12: 2 and 3.\n"
                            "Prime factors of 60: 2, 3, 5.",
                            "Factors divide exactly; prime factors are the prime ones.",
                            [("List factors of 18.", "1, 2, 3, 6, 9, 18"),
                             ("Prime factors of 20?", "2, 5")],
                        ),
                        _n(
                            "Prime Factorization and Factor Trees",
                            "Factor trees break a number into prime factors.",
                            "Express numbers as products of prime factors in power form.",
                            "Factor tree for 36: 36 → 4,9 → 2,2,3,3.\n"
                            "36 = 2 × 2 × 3 × 3 = 2² × 3².\n"
                            "60 = 2² × 3 × 5.\n"
                            "72 = 2³ × 3².",
                            "Factor tree → prime factors written in power form.",
                            [("72 as prime factors in power form?", "2³ × 3²"),
                             ("100 = ?", "2² × 5²")],
                        ),
                        _n(
                            "Factors in Power Form",
                            "Repeated factors are written using exponents.",
                            "Write products of repeated prime factors in index form.",
                            "2 × 2 × 2 = 2³; 3 × 3 = 3².\n"
                            "24 = 2 × 2 × 2 × 3 = 2³ × 3.\n"
                            "90 = 2 × 3² × 5.",
                            "Use exponents to show repeated prime factors.",
                            [("Write 40 in power form.", "2³ × 5"),
                             ("Write 54 in power form.", "2 × 3³")],
                        ),
                    ],
                },
                {
                    "title": "Divisibility Tests",
                    "notes": [
                        _n(
                            "Divisibility by 2, 3, 4, 5, 6, 8, 9, 10, 11",
                            "Divisibility tests quickly check factors without division.",
                            "Apply divisibility rules.",
                            "2: last digit even.\n"
                            "3: digit sum divisible by 3.\n"
                            "4: last two digits divisible by 4.\n"
                            "5: last digit 0 or 5.\n"
                            "6: divisible by 2 and 3.\n"
                            "8: last three digits divisible by 8.\n"
                            "9: digit sum divisible by 9.\n"
                            "10: last digit 0.\n"
                            "11: alternating digit sum difference 0 or multiple of 11.",
                            "Each divisor has a digit-based rule; for 6 check 2 and 3.",
                            [("Is 7 812 divisible by 9?", "Yes (sum 18)"),
                             ("Is 1 320 divisible by 8?", "Yes (320 ÷ 8 = 40)")],
                        ),
                    ],
                },
                {
                    "title": "Greatest Common Divisor (GCD/HCF)",
                    "notes": [
                        _n(
                            "Finding HCF by Listing and Prime Factors",
                            "HCF is the largest number that divides two or more numbers.",
                            "Find HCF by listing and by prime factorization.",
                            "Listing: factors of 12 and 18 → common: 1,2,3,6 → HCF = 6.\n"
                            "Prime: 12 = 2²×3, 18 = 2×3² → HCF = 2×3 = 6.\n"
                            "HCF of 24 and 36: 24=2³×3, 36=2²×3² → HCF = 2²×3 = 12.",
                            "HCF uses common primes with lowest powers.",
                            [("HCF of 20 and 30?", "10"),
                             ("HCF of 16, 24, 40?", "8")],
                        ),
                        _n(
                            "Word Problems Involving HCF",
                            "HCF solves sharing and grouping problems.",
                            "Apply HCF to real-life problems.",
                            "Example: 24 mangoes and 36 oranges are shared equally into identical baskets → HCF = 12 baskets, each with 2 mangoes and 3 oranges.\n"
                            "Example: The largest tile that can cover a 48 cm × 36 cm floor → HCF = 12 cm.",
                            "HCF gives largest equal group size.",
                            [("Two ropes 45 m and 60 m cut into equal pieces. Longest piece?", "15 m")],
                        ),
                    ],
                },
                {
                    "title": "Least Common Multiple (LCM)",
                    "notes": [
                        _n(
                            "Common Multiples and Finding LCM",
                            "LCM is the smallest number divisible by two or more numbers.",
                            "Find LCM by listing and by prime factorization.",
                            "Multiples of 12: 12,24,36...; 18: 18,36... → LCM = 36.\n"
                            "Prime: 12=2²×3, 18=2×3² → LCM = 2²×3² = 36.",
                            "LCM uses all primes with highest powers.",
                            [("LCM of 8 and 12?", "24"),
                             ("LCM of 6 and 9?", "18")],
                        ),
                        _n(
                            "Word Problems Involving LCM",
                            "LCM solves problems where events repeat together.",
                            "Apply LCM to real-life problems.",
                            "Two bells ring every 12 and 18 min → next together after 36 min.\n"
                            "Two taps fill a tank in 6 h and 8 h → cycles coincide after 24 h.",
                            "LCM gives next common event.",
                            [("Buses leave every 15 min and 20 min. Next together?", "60 min"),
                             ("Two taps 6 h and 8 h → coincide after?", "24 h")],
                        ),
                    ],
                },
                {
                    "title": "Integers",
                    "notes": [
                        _n(
                            "Positive and Negative Integers on a Number Line",
                            "Integers include positive, negative and zero.",
                            "Use a number line to order integers and add/subtract.",
                            "Number line: right = add, left = subtract.\n"
                            "+3 + (−5) = −2; −4 − (−6) = 2.\n"
                            "Example: a lift goes −3 then +5 → +2.",
                            "Use the number line for direction.",
                            [("−7 + 12 − (−5)?", "10"),
                             ("−3 − 4?", "−7")],
                        ),
                        _n(
                            "Multiplying and Dividing Integers",
                            "Sign rules determine the result of × and ÷.",
                            "Apply sign rules and BODMAS.",
                            "(+)(+)=+; (−)(−)=+; (+)(−)=−; (−)(+)=−.\n"
                            "(−2)² = 4; −2² = −4 (bracket matters).\n"
                            "6 + 2×(−3) = 0.",
                            "Like signs give +, unlike give −.",
                            [("(−3)×(−4)÷(−2)?", "−6"),
                             ("(−2)³?", "−8")],
                        ),
                        _n(
                            "Order of Operations with Integers",
                            "BODMAS applies to integers too.",
                            "Apply BODMAS to integer expressions.",
                            "Example: −8 + 2 × (−3) = −8 − 6 = −14.\n"
                            "Example: (−5)² − 4×(−2) = 25 + 8 = 33.\n"
                            "Brackets first, then powers, division/multiplication, then addition/subtraction.",
                            "Apply BODMAS in order.",
                            [("Evaluate −10 + 2×(3 − 6).", "−16")],
                        ),
                    ],
                },
                {
                    "title": "Fractions",
                    "notes": [
                        _n(
                            "Types of Fractions and Equivalent Fractions",
                            "Fractions represent parts of a whole and can be classified.",
                            "Classify fractions and find equivalent fractions.",
                            "Proper: num<den (3/4). Improper: num≥den (7/4). Mixed: 1¾.\n"
                            "Equivalent: multiply/divide top and bottom by same number: 2/3 = 4/6 = 6/9.",
                            "Equivalent fractions have the same value.",
                            [("Simplify 18/24.", "3/4"),
                             ("Classify 7/4.", "Improper")],
                        ),
                        _n(
                            "Add, Subtract, Multiply and Divide Fractions",
                            "Each operation has its rule.",
                            "Perform the four operations on fractions.",
                            "Add/Subtract: use LCM. 1/2 + 1/3 = 5/6.\n"
                            "Multiply: 2/3 × 3/4 = 1/2.\n"
                            "Divide: multiply by reciprocal. 2/3 ÷ 4/5 = 5/6.",
                            "Common denominator for +/−; reciprocal for ÷.",
                            [("3/4 − 1/6?", "7/12"),
                             ("2½ ÷ 1¼?", "2")],
                        ),
                        _n(
                            "Mixed Numbers and Word Problems",
                            "Mixed numbers combine a whole number and a fraction.",
                            "Convert mixed numbers and solve fraction word problems.",
                            "2½ = 5/2; 7/3 = 2⅓.\n"
                            "Word problem: A tank is 3/4 full of 40 L → 30 L. After using 1/3 of 30 L → 20 L remain.",
                            "Convert mixed to improper before operating.",
                            [("Convert 3⅔ to improper fraction.", "11/3"),
                             ("Half of 3/4?", "3/8")],
                        ),
                    ],
                },
                {
                    "title": "Decimals",
                    "notes": [
                        _n(
                            "Place Values and Conversion",
                            "Decimals use tenths, hundredths, thousandths.",
                            "Convert between fractions and decimals.",
                            "0.375 → 3 tenths, 7 hundredths, 5 thousandths.\n"
                            "3/4 = 0.75; 0.125 = 1/8.",
                            "Divide numerator by denominator for decimal.",
                            [("5/8 as decimal?", "0.625"),
                             ("0.36 as fraction?", "9/25")],
                        ),
                        _n(
                            "Operations and Recurring Decimals",
                            "Align points for add/subtract; count decimal places for multiply.",
                            "Operate on decimals; identify recurring decimals.",
                            "0.3×0.4 = 0.12 (1+1 decimal places).\n"
                            "3.4567 to 2 d.p. = 3.46.\n"
                            "1/3 = 0.333...; 1/7 = 0.142857...",
                            "Align for +/−; count for ×; recurring repeats forever.",
                            [("0.25 × 0.4?", "0.1"),
                             ("1/6 as recurring decimal?", "0.1666...")],
                        ),
                        _n(
                            "Rounding Off Decimals",
                            "Rounding decimals uses the same digit rule as whole numbers.",
                            "Round decimals to a given number of decimal places.",
                            "Look at the digit after the required place.\n"
                            "3.4567 to 2 d.p. = 3.46 (next digit 6 ≥ 5).\n"
                            "2.341 to 2 d.p. = 2.34 (next digit 1 < 5).",
                            "Check the next digit; ≥5 round up.",
                            [("Round 5.678 to 2 d.p.", "5.68"),
                             ("Round 0.194 to 2 d.p.", "0.19")],
                        ),
                    ],
                },
                {
                    "title": "Squares and Square Roots",
                    "notes": [
                        _n(
                            "Square Numbers and Perfect Squares",
                            "A square number is n×n.",
                            "Identify square numbers and perfect squares.",
                            "Squares: 1,4,9,16,25,36,49,64,81,100.\n"
                            "Perfect squares end in 0,1,4,5,6,9.\n"
                            "2²=4, 3²=9, 4²=16.",
                            "Square number = n × n.",
                            [("Square of 7?", "49"),
                             ("Is 50 a perfect square?", "No")],
                        ),
                        _n(
                            "Square Roots and Estimation",
                            "Square root reverses squaring; estimation brackets non-perfect roots.",
                            "Find and estimate square roots.",
                            "√36 = 6.\n"
                            "√50 between 7 and 8 ≈ 7.1; √200 between 14 and 15 ≈ 14.1.",
                            "Perfect squares have exact roots; estimate others between nearby squares.",
                            [("√144?", "12"),
                             ("Estimate √30 to 1 d.p.", "5.5")],
                        ),
                    ],
                },
                {
                    "title": "Algebraic Expressions",
                    "notes": [
                        _n(
                            "Variables, Constants, Terms and Coefficients",
                            "Algebra uses letters for numbers.",
                            "Identify variables, constants, terms and coefficients.",
                            "In 5x + 3y − 7: variables x, y; coefficients 5, 3; constant −7; terms 5x, 3y, −7.",
                            "Letters are variables; numbers multiplying them are coefficients.",
                            [("Coefficient of y in 4x + 9y?", "9")],
                        ),
                        _n(
                            "Like and Unlike Terms and Simplification",
                            "Like terms have the same variable part.",
                            "Simplify expressions by collecting like terms.",
                            "Like terms: 3x and 5x.\n"
                            "4x + 2y − x + 3y = 3x + 5y.",
                            "Collect only like terms.",
                            [("Simplify 7a − 3b + 2a + b.", "9a − 2b")],
                        ),
                        _n(
                            "Expanding Brackets and Substitution",
                            "Use distributive law; substitute values.",
                            "Expand expressions and substitute values.",
                            "2(3x − 4) = 6x − 8.\n"
                            "(x+2)(x+3) = x² + 5x + 6.\n"
                            "If x=4, 2x+1 = 9.",
                            "Distribute; substitute carefully.",
                            [("Expand 3(2x − 5).", "6x − 15"),
                             ("If x=2, x²+3x?", "10")],
                        ),
                        _n(
                            "Factorization",
                            "Factorizing reverses expansion.",
                            "Factorize common terms and quadratics.",
                            "6x + 9 = 3(2x + 3).\n"
                            "x² + 5x + 6 = (x+2)(x+3).\n"
                            "x² − 9 = (x−3)(x+3).",
                            "Pull out common factors; split quadratics.",
                            [("Factorize x² − 9.", "(x−3)(x+3)"),
                             ("Factorize 4x + 8.", "4(x+2)")],
                        ),
                    ],
                },
                {
                    "title": "Rates, Ratio, Percentages and Proportion",
                    "notes": [
                        _n(
                            "Ratio and Equivalent Ratios",
                            "Ratio compares quantities of the same kind.",
                            "Simplify ratios and form equivalent ratios.",
                            "12:18 = 2:3 (HCF 6).\n"
                            "Equivalent: 2:3 = 4:6 = 6:9.",
                            "Divide by HCF to simplify.",
                            [("Simplify 24:36.", "2:3"),
                             ("Complete equivalent: 2:5 = __:15", "6")],
                        ),
                        _n(
                            "Rates and Direct Proportion",
                            "Rate compares different quantities; direct proportion scales.",
                            "Compute rates and solve direct proportion.",
                            "Rate: 240 km in 4 h = 60 km/h.\n"
                            "Direct proportion y = kx: 5 pens = KSh 75 → 8 pens = KSh 120.",
                            "Rate = quantity per unit; direct proportion scales by constant.",
                            [("Speed for 180 km in 2.5 h?", "72 km/h"),
                             ("8 pens if 5 cost 75?", "KSh 120")],
                        ),
                        _n(
                            "Percentages and Percentage Change",
                            "Percentage is out of 100; percentage change measures increase/decrease.",
                            "Calculate percentages and percentage increase/decrease.",
                            "15% of 240 = 36.\n"
                            "% increase: ((new−old)/old)×100%.\n"
                            "Increase 80 to 92 → 15%.",
                            "% = part/whole×100.",
                            [("Increase 80 to 92 — % increase?", "15%"),
                             ("25% of 80?", "20")],
                        ),
                        _n(
                            "Word Problems on Ratio, Rate and Proportion",
                            "Apply ratio, rate and proportion to real situations.",
                            "Solve mixed word problems.",
                            "Example: Divide 120 sweets in ratio 3:2 → 72 and 48.\n"
                            "Example: 4 workers build a wall in 6 days; 8 workers take 3 days (inverse).",
                            "Use ratio parts or proportion constants.",
                            [("Divide 90 in ratio 4:5.", "40 and 50")],
                        ),
                    ],
                },
                {
                    "title": "Length",
                    "notes": [
                        _n(
                            "Units and Metric Conversions",
                            "Length units convert using powers of 10.",
                            "Convert between mm, cm, m and km.",
                            "10 mm = 1 cm; 100 cm = 1 m; 1000 m = 1 km.\n"
                            "2.5 m = 250 cm; 3 km = 3000 m.",
                            "Use ×/÷ by 10, 100, 1000.",
                            [("Convert 450 cm to m.", "4.5 m"),
                             ("Convert 2 km to cm.", "200 000 cm")],
                        ),
                        _n(
                            "Perimeter of Common Shapes",
                            "Perimeter is the total boundary length.",
                            "Compute perimeters.",
                            "Rectangle: P = 2(l + w).\n"
                            "Square: P = 4s.\n"
                            "Triangle: P = a + b + c.\n"
                            "Example: 7 m × 4 m rectangle → P = 22 m.",
                            "Add all sides.",
                            [("Perimeter of 7m×4m rectangle?", "22 m"),
                             ("Perimeter of square side 5 cm?", "20 cm")],
                        ),
                        _n(
                            "Practical Measurements",
                            "Measurement uses appropriate instruments and units.",
                            "Choose and use measuring instruments.",
                            "Use ruler for short lengths, tape for rooms, metre rule for desks.\n"
                            "Record in appropriate units and estimate before measuring.",
                            "Match instrument to object; record units.",
                            [("Best instrument for a classroom length?", "Tape measure")],
                        ),
                    ],
                },
                {
                    "title": "Area",
                    "notes": [
                        _n(
                            "Area of Squares and Rectangles",
                            "Area is the surface covered.",
                            "Compute areas of squares and rectangles.",
                            "Square: A = s². Rectangle: A = l × w.\n"
                            "Example: 7 m × 4 m → A = 28 m².",
                            "A = s² or lw.",
                            [("Area of 9 cm square?", "81 cm²"),
                             ("Area of 12 m × 5 m rectangle?", "60 m²")],
                        ),
                        _n(
                            "Area of Triangles",
                            "Triangle area uses base and perpendicular height.",
                            "Compute triangle areas.",
                            "A = ½ × base × height.\n"
                            "Example: base 10 cm, height 6 cm → 30 cm².",
                            "A = ½bh.",
                            [("Area of triangle base 8, height 5?", "20 cm²")],
                        ),
                        _n(
                            "Area of Parallelograms and Trapeziums",
                            "Parallelogram and trapezium have their own formulas.",
                            "Compute areas of parallelograms and trapeziums.",
                            "Parallelogram: A = base × height.\n"
                            "Trapezium: A = ½(a + b)h.\n"
                            "Example: trapezium a=6,b=10,h=5 → 40.",
                            "Parallelogram bh; trapezium ½(a+b)h.",
                            [("Trapezium a=6,b=10,h=5?", "40"),
                             ("Parallelogram base 7, height 4?", "28")],
                        ),
                        _n(
                            "Area of Compound Shapes",
                            "Compound shapes combine simple shapes.",
                            "Compute areas of compound shapes.",
                            "Split into rectangles/triangles; add/subtract areas.\n"
                            "L-shape: 8×3 + 2×4 = 32 cm².",
                            "Break into simple shapes.",
                            [("Rectangle 10×4 + triangle base 10, h 3?", "55 cm²")],
                        ),
                    ],
                },
                {
                    "title": "Volume and Capacity",
                    "notes": [
                        _n(
                            "Units of Volume and Capacity Conversions",
                            "Volume units and capacity units convert predictably.",
                            "Convert volume and capacity units.",
                            "1 L = 1000 cm³; 1 m³ = 1000 L.\n"
                            "1 cm³ = 1000 mm³.",
                            "1 L = 1000 cm³.",
                            [("2.5 L in cm³?", "2500 cm³")],
                        ),
                        _n(
                            "Volume of Cubes and Cuboids",
                            "Volume = space occupied.",
                            "Compute volumes of cubes and cuboids.",
                            "V cube = s³; V cuboid = lwh.\n"
                            "Example: cuboid 6×4×3 → 72 cm³.",
                            "V = lwh.",
                            [("Cuboid 6×4×3 volume?", "72 cm³")],
                        ),
                        _n(
                            "Practical Problems on Volume and Capacity",
                            "Apply volume to containers.",
                            "Solve practical volume/capacity problems.",
                            "A tank 2 m × 1 m × 0.5 m holds 1 m³ = 1000 L.\n"
                            "If 200 L used, 800 L remain.",
                            "Convert m³ to L by ×1000.",
                            [("Tank 3 m × 2 m × 0.5 m in litres?", "3000 L")],
                        ),
                    ],
                },
                {
                    "title": "Mass, Density and Weight",
                    "notes": [
                        _n(
                            "Units of Mass and Mass vs Weight",
                            "Mass is matter; weight is gravitational force.",
                            "Convert mass units and distinguish mass/weight.",
                            "1000 mg = 1 g; 1000 g = 1 kg; 1000 kg = 1 tonne.\n"
                            "W = mg (g ≈ 10 m/s²).\n"
                            "5 kg mass → weight ≈ 50 N.",
                            "W = mg; mass is constant, weight varies.",
                            [("Weight of 2 kg (g=10)?", "20 N")],
                        ),
                        _n(
                            "Density and Calculations",
                            "Density = mass ÷ volume.",
                            "Compute density and solve problems.",
                            "Density = m/V. 200 g / 50 cm³ = 4 g/cm³.\n"
                            "300 g / 60 cm³ = 5 g/cm³.",
                            "Density = mass/volume.",
                            [("Density 300 g / 60 cm³?", "5 g/cm³")],
                        ),
                        _n(
                            "Word Problems on Mass, Density and Weight",
                            "Apply density and weight to real objects.",
                            "Solve word problems.",
                            "A block 10 cm³ has density 2 g/cm³ → mass 20 g.\n"
                            "Weight of 20 g on Earth ≈ 0.2 N.",
                            "Rearrange m = ρV or V = m/ρ.",
                            [("Mass of 15 cm³ at 3 g/cm³?", "45 g")],
                        ),
                    ],
                },
                {
                    "title": "Time",
                    "notes": [
                        _n(
                            "Time Units and 12/24-hour Clocks",
                            "Time units convert; clocks show 12 or 24 hour time.",
                            "Convert units and clocks; find intervals.",
                            "60 s = 1 min; 60 min = 1 h.\n"
                            "3:45 p.m. = 15:45.\n"
                            "08:40 → 11:15 is 2 h 35 min.",
                            "Add 12 to p.m.; compute intervals.",
                            [("6:30 p.m. in 24-hour?", "18:30"),
                             ("09:15 + 1 h 40 min?", "10:55")],
                        ),
                        _n(
                            "Time Calculations and Timetables",
                            "Timetables list events and times.",
                            "Read timetables and calculate durations.",
                            "Bus leaves 07:30, arrives 10:45 → journey 3 h 15 min.\n"
                            "Timetable example: Mathematics 08:00–09:20; break 09:20–09:40.",
                            "Subtract start from end time.",
                            [("Journey 07:30 to 10:45?", "3 h 15 min")],
                        ),
                        _n(
                            "Time Zones",
                            "Earth rotates 360° in 24 h → 15° per hour.",
                            "Calculate time differences using longitude.",
                            "15° longitude = 1 hour.\n"
                            "East is ahead in time.\n"
                            "30°E is 2 h ahead of 0°.",
                            "15°=1 hour; east ahead.",
                            [("Time difference 0° and 45°E?", "3 h")],
                        ),
                    ],
                },
                {
                    "title": "Linear Equations",
                    "notes": [
                        _n(
                            "Simple Equations and Brackets",
                            "Solve by doing same operation both sides.",
                            "Solve simple equations and equations with brackets.",
                            "3x+5=20 → x=5.\n"
                            "2(x−3)=10 → x=8.",
                            "Isolate x.",
                            [("4x−7=21?", "x=7")],
                        ),
                        _n(
                            "Equations Involving Fractions",
                            "Clear fractions using LCM.",
                            "Solve equations with fractions.",
                            "x/2 + x/3 = 5 → multiply by 6 → 3x+2x=30 → x=6.",
                            "Multiply by LCM of denominators.",
                            [("x/4 + 2 = 5?", "x=12")],
                        ),
                        _n(
                            "Forming Equations from Word Problems",
                            "Translate words into equations.",
                            "Form and solve equations from word problems.",
                            "Number + 7 = 19 → x + 7 = 19 → x = 12.\n"
                            "Twice a number minus 5 is 11 → 2x − 5 = 11 → x = 8.",
                            "Let the unknown be x; translate; solve.",
                            [("Sum of two consecutive numbers is 21.", "x + (x+1) = 21 → x = 10, numbers 10, 11"),
                             ("Twice a number is 18.", "x = 9")],
                        ),
                    ],
                },
                {
                    "title": "Commercial Arithmetic",
                    "notes": [
                        _n(
                            "Profit and Loss",
                            "Profit = SP−CP; loss when SP<CP.",
                            "Calculate profit, loss and percentages.",
                            "Profit = SP−CP; %profit = profit/CP ×100%.\n"
                            "CP 400, SP 500 → 25% profit.\n"
                            "CP 500, SP 450 → loss 50 → 10% loss.",
                            "Compare SP to CP.",
                            [("CP 250, SP 300 — %profit?", "20%")],
                        ),
                        _n(
                            "Discounts and Commission",
                            "Discount on marked price; commission on sales.",
                            "Calculate discount and commission.",
                            "Discount = rate × marked price.\n"
                            "20% off 1500 → 1200.\n"
                            "5% commission on 40 000 → 2000.",
                            "Discount vs marked price; commission vs sales.",
                            [("Marked 800, 15% discount → SP?", "680"),
                             ("5% commission on 40 000?", "2 000")],
                        ),
                        _n(
                            "Simple Interest and Currency Exchange",
                            "SI formula and exchange rates.",
                            "Compute SI and convert currencies.",
                            "I = PRT/100. 10 000 at 8% for 3 yrs → 2 400.\n"
                            "Currency: multiply by rate. $50 at 130 → KSh 6 500.",
                            "I=PRT/100; amount = P+I.",
                            [("SI on 20 000 at 5% for 4 yrs?", "4 000")],
                        ),
                    ],
                },
                {
                    "title": "Coordinates and Graphs",
                    "notes": [
                        _n(
                            "Cartesian Plane, Ordered Pairs and Plotting Points",
                            "The Cartesian plane locates points using (x, y).",
                            "Plot and read ordered pairs.",
                            "Origin (0,0); quadrants I–IV.\n"
                            "Plot (2,3): move 2 right, 3 up.\n"
                            "Plot (1,1).",
                            "Ordered pair = (x, y).",
                            [("Quadrant of (−3, 2)?", "II")],
                        ),
                        _n(
                            "Drawing and Reading Linear Graphs",
                            "A straight line has equation y = mx + c.",
                            "Draw and read linear graphs.",
                            "Gradient = (y₂−y₁)/(x₂−x₁).\n"
                            "y=2x+1: plot (0,1) and (2,5).\n"
                            "At x=3, y=7.",
                            "y=mx+c; m gradient; c y-intercept.",
                            [("Gradient (0,1) to (2,5)?", "2"),
                             ("y-intercept y=3x−2?", "−2")],
                        ),
                    ],
                },
                {
                    "title": "Angles and Plane Figures",
                    "notes": [
                        _n(
                            "Types of Angles and Angles on a Straight Line / at a Point",
                            "Angles form where two rays meet.",
                            "Identify angle types and apply line/point angle properties.",
                            "Acute<90°, right=90°, obtuse 90–180°, straight=180°, reflex>180°.\n"
                            "Straight line 180°; point 360°; vertically opposite equal.",
                            "180° line, 360° point.",
                            [("Straight line 45°+x?", "135°")],
                        ),
                        _n(
                            "Parallel Lines and Angle Pairs",
                            "Parallel lines create equal or supplementary angle pairs.",
                            "Apply parallel line angle properties.",
                            "Corresponding (F) equal; alternate (Z) equal; co-interior (C) sum 180°.",
                            "F=equal, Z=equal, C=180°.",
                            [("Co-interior pair?", "Sum 180°")],
                        ),
                        _n(
                            "Triangles and Quadrilaterals",
                            "Triangle interior 180°; quadrilateral 360°.",
                            "Use triangle and quadrilateral properties.",
                            "Triangle interior = 180°; exterior = sum opposite interior.\n"
                            "Quadrilateral interior = 360°.\n"
                            "Parallelogram: opposite angles equal.\n"
                            "Rectangle: all 90°.",
                            "Triangle 180°; quadrilateral 360°.",
                            [("Triangle 50°,60° third?", "70°"),
                             ("Parallelogram angle next to 70°?", "110°")],
                        ),
                        _n(
                            "Interior and Exterior Angles",
                            "Exterior angle of a triangle equals sum of two opposite interior angles.",
                            "Compute interior/exterior angles.",
                            "In a triangle with interior 50° and 60°, exterior at third vertex = 110°.\n"
                            "Interior + adjacent exterior = 180°.",
                            "Exterior = sum of opposite interiors.",
                            [("Triangle interiors 40°, 70° — exterior opposite 40°+70°?", "110°")],
                        ),
                    ],
                },
                {
                    "title": "Geometric Constructions",
                    "notes": [
                        _n(
                            "Measuring and Constructing Angles",
                            "Angles are measured/constructed using a protractor.",
                            "Measure and construct angles.",
                            "Place protractor centre on vertex, baseline on one arm, read scale.\n"
                            "Construct 60°: draw arc from vertex, same radius arc from intersection.",
                            "Use protractor; 60° from arcs.",
                            [("Instrument for measuring angles?", "Protractor")],
                        ),
                        _n(
                            "Perpendicular and Angle Bisectors",
                            "Bisectors divide segments or angles into two equal parts.",
                            "Construct perpendicular bisector and angle bisector.",
                            "Perpendicular bisector: equal arcs from both endpoints.\n"
                            "Angle bisector: arcs cutting arms, then equal arcs; join vertex.",
                            "Equal-radius arcs for bisectors.",
                            [("How to bisect an angle?", "Draw arcs from vertex cutting arms, then arcs from those cuts, join vertex.")],
                        ),
                        _n(
                            "Constructing Triangles and Loci Introduction",
                            "Triangles are constructed from given sides/angles; a locus is a set of points.",
                            "Construct triangles and understand loci.",
                            "Triangle from SSS, SAS, ASA.\n"
                            "Locus: points satisfying a condition (e.g., distance r from a point → circle).",
                            "Equal-radius arcs for bisectors; loci are point sets.",
                            [("Triangle construction needs how many sides for SSS?", "Three")],
                        ),
                    ],
                },
                {
                    "title": "Scale Drawing",
                    "notes": [
                        _n(
                            "Scale and Drawing to Scale",
                            "Scale converts map distance to ground distance.",
                            "Use scale and draw to scale.",
                            "1:50 000 → 1 cm = 0.5 km.\n"
                            "4 cm on map = 2 km ground.",
                            "Scale converts map→ground.",
                            [("Map 1:100 000, 3 cm ground?", "3 km")],
                        ),
                        _n(
                            "Measuring Distances, Bearings and Map Interpretation",
                            "Bearings give direction clockwise from North.",
                            "Measure distances, write/read bearings and interpret maps.",
                            "Bearings clockwise from North; 3 digits (045°).\n"
                            "NE = 045°, SE = 135°.",
                            "Bearings 3 digits; scale for distance.",
                            [("SE as 3 digits?", "135°")],
                        ),
                    ],
                },
                {
                    "title": "Common Solids",
                    "notes": [
                        _n(
                            "Cubes, Cuboids, Cylinders, Cones, Prisms and Pyramids",
                            "Solids are 3-D shapes with faces, edges and vertices.",
                            "Identify properties of common solids.",
                            "Cube/cuboid: 6 faces, 12 edges, 8 vertices.\n"
                            "Cylinder: 2 circular faces + curved; 2 edges.\n"
                            "Cone: 1 circular face + curved; 1 vertex.\n"
                            "Prism: uniform cross-section. Pyramid: apex + base.",
                            "Count faces, edges, vertices.",
                            [("Faces of cube?", "6"),
                             ("Vertices of cone?", "1")],
                        ),
                    ],
                },
            ],
        },
        # ================================================================
        # FORM 2
        # ================================================================
        {
            "title": "Form 2 - Algebra, Geometry and Statistics",
            "subtopics": [
                {
                    "title": "Cubes and Cube Roots",
                    "notes": [
                        _n(
                            "Cube Numbers and Perfect Cubes",
                            "Cube is n×n×n.",
                            "Identify cube numbers and perfect cubes.",
                            "1³=1, 2³=8, 3³=27, 4³=64, 5³=125, 6³=216.",
                            "Cube = n×n×n.",
                            [("Cube of 4?", "64")],
                        ),
                        _n(
                            "Cube Roots and Estimation",
                            "Cube root reverses cubing; estimate between perfect cubes.",
                            "Find and estimate cube roots.",
                            "∛64 = 4; ∛125 = 5; ∛216 = 6.\n"
                            "∛30 between 3 and 4 ≈ 3.1.",
                            "Cube root undoes cubing.",
                            [("∛216?", "6"),
                             ("∛70 between which integers?", "4 and 5")],
                        ),
                    ],
                },
                {
                    "title": "Reciprocals",
                    "notes": [
                        _n(
                            "Meaning and Finding Reciprocals of Fractions and Decimals",
                            "Reciprocal of a is 1/a.",
                            "Find reciprocals of numbers, fractions, decimals.",
                            "Reciprocal of 4 is 1/4; of 3/5 is 5/3; of 0.5 is 2; of 0 undefined.",
                            "Flip fraction; 1/a.",
                            [("Reciprocal of 2/7?", "7/2")],
                        ),
                        _n(
                            "Operations Involving Reciprocals",
                            "Dividing by a fraction = multiplying by its reciprocal.",
                            "Use reciprocals in division.",
                            "2 ÷ 1/4 = 8.\n"
                            "6 ÷ 3/5 = 10.",
                            "Multiply by reciprocal to divide.",
                            [("2 ÷ 1/5?", "10")],
                        ),
                    ],
                },
                {
                    "title": "Indices and Logarithms",
                    "notes": [
                        _n(
                            "Laws of Indices",
                            "Powers with same base have simple rules.",
                            "Apply index laws.",
                            "aᵐ×aⁿ=aᵐ⁺ⁿ; aᵐ÷aⁿ=aᵐ⁻ⁿ; (aᵐ)ⁿ=aᵐⁿ; a⁰=1; a⁻ⁿ=1/aⁿ; a^(1/n)=ⁿ√a.\n"
                            "2³×2⁴=128; 5⁻²=1/25.",
                            "Add/subtract indices for ×/÷.",
                            [("3⁴×3⁻²?", "9"),
                             ("5⁻²?", "1/25")],
                        ),
                        _n(
                            "Standard Form",
                            "Standard form is a×10ⁿ with 1≤a<10.",
                            "Write numbers in standard form.",
                            "45 000 = 4.5×10⁴.\n"
                            "0.0032 = 3.2×10⁻³.\n"
                            "0.00045 = 4.5×10⁻⁴.",
                            "Move decimal; exponent = movement.",
                            [("45 000 in std form?", "4.5×10⁴"),
                             ("0.00045?", "4.5×10⁻⁴")],
                        ),
                        _n(
                            "Introduction to Logarithms and Log Tables",
                            "Log is inverse of power; log₁₀ 100=2.",
                            "Evaluate simple logs and use log laws.",
                            "If a=10ⁿ, log₁₀ a = n.\n"
                            "log 100 = 2; log 1000 = 3.\n"
                            "log(ab) = log a + log b.\n"
                            "log(a/b) = log a − log b.\n"
                            "log(aⁿ) = n log a.",
                            "Logs turn products into sums.",
                            [("log 1000?", "3"),
                             ("log 20 + log 5?", "2")],
                        ),
                    ],
                },
                {
                    "title": "Equations and Straight Lines",
                    "notes": [
                        _n(
                            "Simultaneous Equations and Graphical Solutions",
                            "Solve two equations together; graphs intersect at solution.",
                            "Solve by elimination, substitution and graphs.",
                            "2x+y=7, x−y=2 → add → 3x=9 → x=3 → y=1.\n"
                            "Substitution: x=y+2 → 2(y+2)+y=7 → y=1, x=3.\n"
                            "Graph: intersect at (3,1).",
                            "Eliminate, solve, substitute back.",
                            [("x+y=10, x−y=2?", "x=6, y=4")],
                        ),
                        _n(
                            "Gradient, Equation of a Straight Line and Intercepts",
                            "y = mx + c describes a line.",
                            "Find gradients, intercepts and equations.",
                            "Gradient = (y₂−y₁)/(x₂−x₁).\n"
                            "(1,2),(4,8) → m=2.\n"
                            "y-intercept is c; x-intercept is when y=0.\n"
                            "Parallel lines have equal gradients.",
                            "m = rise/run; y=mx+c.",
                            [("Gradient (1,2) to (4,8)?", "2")],
                        ),
                    ],
                },
                {
                    "title": "Reflection and Congruence",
                    "notes": [
                        _n(
                            "Reflection, Object and Image, Lines of Symmetry",
                            "Reflection flips a shape across a mirror line.",
                            "Reflect shapes; identify lines of symmetry.",
                            "(2,3) in x-axis → (2,−3); y-axis → (−2,3).\n"
                            "Symmetry: square 4, rectangle 2, equilateral 3, circle ∞.",
                            "Mirror line is perpendicular bisector.",
                            [("Reflect (4,−1) in x-axis?", "(4,1)"),
                             ("Lines of symmetry of square?", "4")],
                        ),
                        _n(
                            "Congruence and Tests",
                            "Congruent shapes match exactly.",
                            "Apply congruence tests.",
                            "Tests: SSS, SAS, ASA, RHS.",
                            "Congruent = identical size & shape.",
                            [("List three congruence tests.", "SSS, SAS, ASA")],
                        ),
                    ],
                },
                {
                    "title": "Rotation",
                    "notes": [
                        _n(
                            "Rotation: Centre, Angle, Direction and Images",
                            "Rotation uses centre, angle and direction.",
                            "Find centre/angle/direction of rotation and draw images.",
                            "90° cw: (x,y)→(y,−x); 90° ccw: (x,y)→(−y,x); 180°: (x,y)→(−x,−y).\n"
                            "(3,2) 90° cw → (2,−3).",
                            "Use centre+angle+direction.",
                            [("Rotate (2,5) 90° ccw?", "(−5,2)"),
                             ("180° of (4,1)?", "(−4,−1)")],
                        ),
                    ],
                },
                {
                    "title": "Similarity and Enlargement",
                    "notes": [
                        _n(
                            "Similar Figures, Scale Factors and Ratios",
                            "Similar figures have the same shape; enlargement scales.",
                            "Use scale factors and ratio rules.",
                            "Length ratio k; area k²; volume k³.\n"
                            "Sides 3,4,5 enlarged k=2 → 6,8,10; area ×4.",
                            "Lengths k, areas k², volumes k³.",
                            [("Scale 3 → area ratio?", "9:1")],
                        ),
                    ],
                },
                {
                    "title": "Pythagoras' Theorem",
                    "notes": [
                        _n(
                            "Statement of the Theorem and Finding Unknown Sides",
                            "Right triangle: hypotenuse² = sum of squares.",
                            "Find unknown sides and solve applications.",
                            "a=3,b=4 → c=5.\n"
                            "c=13,a=5 → b=12.\n"
                            "Triples: (3,4,5),(5,12,13),(8,15,17).",
                            "c = √(a²+b²).",
                            [("c if a=6,b=8?", "10"),
                             ("b if c=17,a=8?", "15")],
                        ),
                    ],
                },
                {
                    "title": "Trigonometry I (SOH CAH TOA)",
                    "notes": [
                        _n(
                            "Sine, Cosine and Tangent Ratios and Applications",
                            "Ratios relate sides to angles.",
                            "Use SOH CAH TOA to find sides/angles and apply in real problems.",
                            "sinθ=opp/hyp; cosθ=adj/hyp; tanθ=opp/adj.\n"
                            "opp=3,hyp=5 → sinθ=0.6 → θ≈36.9°.",
                            "SOH CAH TOA.",
                            [("tanθ if opp=4,adj=3?", "4/3"),
                             ("θ if sinθ=0.5?", "30°")],
                        ),
                    ],
                },
                {
                    "title": "Area of a Triangle",
                    "notes": [
                        _n(
                            "Area = ½bh, ½ab sinC and Composite Figures",
                            "Trig area formula works for any triangle.",
                            "Calculate triangle areas and composite areas.",
                            "A = ½bh; A = ½ab sinC.\n"
                            "a=6,b=8,C=30° → A = 12.\n"
                            "Composite: split into triangles and add areas.",
                            "Use ½bh or ½ab sinC.",
                            [("a=4,b=5,C=90°?", "10"),
                             ("base 10,height 4?", "20")],
                        ),
                    ],
                },
                {
                    "title": "Area of Quadrilaterals and Other Polygons",
                    "notes": [
                        _n(
                            "Parallelograms, Rhombuses, Trapeziums, Regular Polygons and Compound Shapes",
                            "Each quadrilateral has an area formula.",
                            "Compute areas of quadrilaterals, regular polygons and compound shapes.",
                            "Parallelogram bh; rhombus ½d₁d₂; trapezium ½(a+b)h.\n"
                            "Regular polygon ½ P a.\n"
                            "Compound: split and add.",
                            "Each shape has its formula.",
                            [("Trapezium a=6,b=10,h=5?", "40"),
                             ("Rhombus d₁=6,d₂=8?", "24")],
                        ),
                    ],
                },
                {
                    "title": "Area of Parts of a Circle",
                    "notes": [
                        _n(
                            "Circumference, Area, Semicircles, Sectors, Arcs and Segments",
                            "Circle area and circumference use πr² and 2πr.",
                            "Compute parts of a circle.",
                            "A=πr²; C=2πr; r=7 → A=154.\n"
                            "Semicircle A = ½πr².\n"
                            "Sector = θ/360×πr²; arc = θ/360×2πr.\n"
                            "Segment = sector − triangle.",
                            "Use πr², 2πr, θ/360.",
                            [("Area r=5 (π=3.14)?", "78.5 cm²"),
                             ("Sector 60° r=6?", "≈18.84 cm²")],
                        ),
                    ],
                },
                {
                    "title": "Surface Area of Solids",
                    "notes": [
                        _n(
                            "SA of Cubes, Cuboids, Cylinders, Cones, Prisms, Pyramids",
                            "SA is total exposed area.",
                            "Compute SA of each solid.",
                            "Cube 6s²; cuboid 2(lw+lh+wh); cylinder 2πr²+2πrh; cone πr²+πrl; sphere 4πr².\n"
                            "Pyramid SA = base + ½ perimeter×slant; prism SA = 2×base + lateral.",
                            "Match formula to solid; open solids omit missing face.",
                            [("SA sphere r=7 (π=22/7)?", "616 cm²"),
                             ("SA cube side 3?", "54 cm²")],
                        ),
                    ],
                },
                {
                    "title": "Volume of Solids",
                    "notes": [
                        _n(
                            "Volumes of Prisms, Cylinders, Cones, Pyramids, Spheres and Composite Solids",
                            "Volume measures space occupied.",
                            "Compute volumes including composite solids.",
                            "Prism V=Ah; cylinder πr²h; cone ⅓πr²h; pyramid ⅓ base×height; sphere 4/3 πr³.\n"
                            "Cylinder r=7, h=10 → 1540 cm³.",
                            "Cones/pyramids carry ⅓.",
                            [("Cylinder r=3,h=7 (π=3.14)?", "≈197.8 cm³"),
                             ("Sphere r=3?", "≈113.04 cm³")],
                        ),
                    ],
                },
                {
                    "title": "Quadratic Expressions and Equations",
                    "notes": [
                        _n(
                            "Expanding, Factorizing, Perfect Squares and Word Problems",
                            "Quadratic has x².",
                            "Expand, factorize, recognize perfect squares and solve quadratics.",
                            "(x+2)(x+3) = x²+5x+6.\n"
                            "x²+5x+6 → (x+2)(x+3).\n"
                            "x²−9 = (x−3)(x+3).\n"
                            "(x+3)² = x²+6x+9 (perfect square).\n"
                            "Word problem: x(x+1)=30 → x=5.",
                            "Reverse expansion by factorizing; set zero to solve.",
                            [("Factorize x²+7x+12.", "(x+3)(x+4)"),
                             ("Solve x²−7x+10=0.", "x=2 or 5")],
                        ),
                    ],
                },
                {
                    "title": "Linear Inequalities",
                    "notes": [
                        _n(
                            "Inequality Symbols, Solving, Number Lines and Graphs",
                            "Inequalities compare expressions.",
                            "Solve linear inequalities and represent on number lines/graphs.",
                            "3x−4<11 → x<5.\n"
                            "−2x≥6 → x≤−3 (flip sign).\n"
                            "Open circle <, closed ≤.\n"
                            "Graph: shade region satisfying inequality.",
                            "Flip when multiplying/dividing by negative.",
                            [("Solve 5−2x>1.", "x<2"),
                             ("x≥−1 on number line?", "Closed circle at −1, shaded right")],
                        ),
                    ],
                },
                {
                    "title": "Linear Motion",
                    "notes": [
                        _n(
                            "Distance, Speed, Time, Average Speed and Graphs",
                            "Speed = distance/time; graphs give speed/acceleration.",
                            "Use speed formula and interpret d–t and v–t graphs.",
                            "Speed = d/t; avg speed = total distance ÷ total time.\n"
                            "240 km in 3 h → 80 km/h.\n"
                            "d–t graph gradient = speed; v–t area = distance.",
                            "d=st; avg uses totals.",
                            [("150 km in 2 h speed?", "75 km/h"),
                             ("100 m in 12.5 s speed?", "8 m/s")],
                        ),
                    ],
                },
                {
                    "title": "Statistics",
                    "notes": [
                        _n(
                            "Data Collection, Frequency Tables, Mean, Median, Mode and Range",
                            "Summarize numerical data.",
                            "Collect data and calculate the four basic measures.",
                            "Mean = sum ÷ count; median = middle; mode = most frequent; range = max−min.\n"
                            "4,7,9,4,6 → mean 6, median 6, mode 4, range 5.",
                            "Mean, median, mode, range.",
                            [("Mean 2,4,6,8,10?", "6"),
                             ("Mode 3,3,5,7,3?", "3")],
                        ),
                        _n(
                            "Bar Charts, Pie Charts and Histograms",
                            "Organize data and visualize it.",
                            "Draw bar and pie charts and histograms.",
                            "Pie angle = freq/total × 360°.\n"
                            "Example: 10 out of 40 → 90°.\n"
                            "Histogram: frequency = area.",
                            "Pie charts use freq/total×360°.",
                            [("Pie 10/40?", "90°"),
                             ("Histogram frequency = ?", "Area")],
                        ),
                    ],
                },
                {
                    "title": "Angle Properties of a Circle",
                    "notes": [
                        _n(
                            "Chords, Arcs, Centre and Circumference Angles, Semicircle, Cyclic Quadrilaterals",
                            "Relate arcs, chords, centre and circumference angles.",
                            "Apply circle theorems.",
                            "Centre angle = 2× circumference on same arc.\n"
                            "Angle in semicircle = 90°.\n"
                            "Angles in same segment equal.\n"
                            "Cyclic quad opposite angles sum 180°.\n"
                            "Perpendicular from centre bisects chord.\n"
                            "Tangent ⊥ radius at point of contact.",
                            "Centre double; semicircle 90°; cyclic quad 180°.",
                            [("Circumference angle 40° → centre?", "80°"),
                             ("Cyclic quad opposite of 110°?", "70°")],
                        ),
                    ],
                },
                {
                    "title": "Vectors",
                    "notes": [
                        _n(
                            "Scalar and Vector Quantities, Notation, Addition, Scalar Multiplication, Position Vectors, Magnitude, Translation Vectors",
                            "Vectors have magnitude and direction.",
                            "Add, scalar-multiply, find magnitude and use position/translation vectors.",
                            "Column vector (x,y); magnitude = √(x²+y²).\n"
                            "(2,3)+(4,−1)=(6,2).\n"
                            "3(2,−1)=(6,−3).\n"
                            "Position vector OP=(x,y).\n"
                            "|(3,4)|=5.",
                            "Add component-wise; magnitude √(x²+y²).",
                            [("(1,5)+(3,−2)?", "(4,3)"),
                             ("|(6,8)|?", "10")],
                        ),
                    ],
                },
            ],
        },
        # ================================================================
        # FORM 3
        # ================================================================
        {
            "title": "Form 3 - Advanced Algebra, Trigonometry and Probability",
            "subtopics": [
                {
                    "title": "Quadratic Equations II",
                    "notes": [
                        _n(
                            "Completing the Square and Quadratic Formula",
                            "Not all quadratics factorize; formula and completing square always work.",
                            "Solve quadratics by completing the square and formula.",
                            "x²+6x+2=0 → (x+3)²=7 → x=−3±√7.\n"
                            "Formula x=(−b±√(b²−4ac))/2a.\n"
                            "x²+4x+3=0 → x=−1 or −3.",
                            "Rewrite as (x+p)²=q or use formula.",
                            [("Complete square x²+4x+1=0.", "(x+2)²=3 → x=−2±√3"),
                             ("Solve x²−5x+6=0 via formula.", "x=2 or 3")],
                        ),
                        _n(
                            "Nature of Roots and Graphs of Quadratic Functions",
                            "Discriminant D=b²−4ac classifies roots; graph is parabola.",
                            "Determine nature of roots and sketch parabolas.",
                            "D>0 two real; D=0 one repeated; D<0 none.\n"
                            "y=ax²+bx+c opens up if a>0, down if a<0.",
                            "Discriminant classifies roots.",
                            [("Discriminant x²+2x+5=0?", "−16, no real roots")],
                        ),
                    ],
                },
                {
                    "title": "Approximation and Errors",
                    "notes": [
                        _n(
                            "Significant Figures, Decimal Places and Rounding Off",
                            "Rounding uses s.f. and d.p.",
                            "Round to s.f. and d.p.",
                            "45 372 to 3 s.f. = 45 400; 0.004576 to 2 s.f. = 0.0046.\n"
                            "3.14159 to 2 d.p. = 3.14.",
                            "Count s.f. from first non-zero digit.",
                            [("0.006789 to 2 s.f.?", "0.0068"),
                             ("3.14159 to 2 d.p.?", "3.14")],
                        ),
                        _n(
                            "Absolute Error, Percentage Error and Bounds",
                            "Error measures approximation difference.",
                            "Compute errors and bounds.",
                            "Abs error = |approx − exact|.\n"
                            "% error = abs error / exact × 100%.\n"
                            "5.6 (1 d.p.) bounds: 5.55 and 5.65.",
                            "±½ unit for bounds.",
                            [("12 to nearest whole bounds?", "11.5 and 12.5"),
                             ("Exact 4.8, approx 5 → % error?", "≈4.17%")],
                        ),
                    ],
                },
                {
                    "title": "Trigonometry II",
                    "notes": [
                        _n(
                            "Trigonometric Identities, Compound Angles, Sine and Cosine Rules, Applications",
                            "Identities relate ratios; sine/cosine rules solve non-right triangles.",
                            "Use identities, compound angles, sine/cosine rules and area formula.",
                            "sin²θ+cos²θ=1; tanθ=sinθ/cosθ.\n"
                            "Sine rule a/sinA=b/sinB=c/sinC.\n"
                            "Cosine rule a²=b²+c²−2bc cosA.\n"
                            "Area = ½ab sinC.",
                            "Sine rule for pairs; cosine rule for SAS/SSS; area ½ab sinC.",
                            [("Sine rule: A=40°, a=8, B=60° → b?", "≈10.78"),
                             ("Cosine rule: b=3, c=5, A=90° → a?", "≈5.83")],
                        ),
                    ],
                },
                {
                    "title": "Surds",
                    "notes": [
                        _n(
                            "Meaning, Simplifying, Addition, Subtraction, Multiplication, Division and Rationalizing Denominators",
                            "A surd is an irrational root.",
                            "Simplify surds, operate on them and rationalize denominators.",
                            "√12=2√3; √50=5√2.\n"
                            "3√2+5√2=8√2; √2+√3 cannot combine.\n"
                            "2√3×3√2=6√6.\n"
                            "1/√2 = √2/2; 1/(3−√2) = (3+√2)/7.",
                            "Extract perfect squares; conjugate for two-term surds.",
                            [("√72?", "6√2"),
                             ("3√3 + 2√3?", "5√3"),
                             ("2/√5?", "2√5/5")],
                        ),
                    ],
                },
                {
                    "title": "Further Logarithms",
                    "notes": [
                        _n(
                            "Log Laws, Change of Base, Logarithmic Equations and Applications",
                            "Advanced log applications.",
                            "Apply log laws, change of base and solve log equations.",
                            "log(ab)=loga+logb; log(a/b)=loga−logb; log aⁿ=n log a.\n"
                            "log_b a = log a / log b.\n"
                            "log₂x=3 → x=8; log x+log4=2 → x=25.",
                            "Use laws; change base for others.",
                            [("log₃x=2?", "x=9"),
                             ("log8+log125?", "3")],
                        ),
                    ],
                },
                {
                    "title": "Commercial Arithmetic II",
                    "notes": [
                        _n(
                            "Compound Interest, Depreciation, Hire Purchase, Installments, Exchange Rates, Appreciation",
                            "Advanced money calculations.",
                            "Compute CI, depreciation, HP, installments, exchange rates and appreciation.",
                            "A=P(1+r/100)ⁿ; depreciation A=P(1−r/100)ⁿ.\n"
                            "10 000 at 10% 2 yrs → 12 100 → CI 2 100.\n"
                            "80 000 at 25% 2 yrs → 45 000.\n"
                            "Price 60 000, dep 20 000, 8 inst → 5 000 each.",
                            "Compound growth/decay factors; HP = deposit + balance/instalments.",
                            [("CI on 5 000 at 10% 2 yrs?", "1 050"),
                             ("Car 200 000 at 20% 2 yrs?", "128 000")],
                        ),
                    ],
                },
                {
                    "title": "Circle Chords and Tangents",
                    "notes": [
                        _n(
                            "Chord Properties, Perpendicular Bisectors, Tangents, Intersecting Chords and Tangent Properties",
                            "Properties of chords and tangents.",
                            "Apply chord/tangent theorems.",
                            "Perpendicular from centre bisects chord.\n"
                            "Equal chords → equal centre angles.\n"
                            "Tangent ⊥ radius; tangents from external point equal.\n"
                            "Tangent-chord angle = angle in alternate segment.\n"
                            "Intersecting chords: AP×PB = CP×PD.",
                            "Chord bisector passes centre; tangents equal; tangent ⊥ radius.",
                            [("Chord 10, distance 12 → radius?", "13 cm"),
                             ("Two tangents from P?", "Equal")],
                        ),
                    ],
                },
                {
                    "title": "Matrices",
                    "notes": [
                        _n(
                            "Matrix Notation, Types, Addition, Subtraction, Multiplication, Determinants and Inverse Matrices",
                            "Arrays with element operations.",
                            "Add, subtract, multiply; find determinant and inverse.",
                            "[[1,2],[3,4]]×[[5],[6]] = [[17],[39]].\n"
                            "Identity [[1,0],[0,1]].\n"
                            "det([[a,b],[c,d]])=ad−bc.\n"
                            "Inverse=(1/det)[[d,−b],[−c,a]].\n"
                            "det [[3,2],[4,5]] = 15−8 = 7.",
                            "Row×column; det=ad−bc; invert only if det ≠ 0.",
                            [("[[1,0],[0,1]]×[[7],[9]]?", "[[7],[9]]"),
                             ("det [[3,2],[4,5]]?", "7")],
                        ),
                    ],
                },
                {
                    "title": "Formulae and Variation",
                    "notes": [
                        _n(
                            "Changing the Subject and Direct, Inverse, Joint and Partial Variation",
                            "Formulae relate variables; variation describes proportionality.",
                            "Change subject and solve variation problems.",
                            "y=(x+3)/2 → x=2y−3.\n"
                            "Direct y=kx; inverse y=k/x; joint y=kxz; partial y=k₁x+k₂z.\n"
                            "y=12 when x=4 → k=3 → y=3x.\n"
                            "y=6 when x=2 inverse → k=12 → y=12/x.",
                            "Find k then write equation.",
                            [("Make x subject y=2x+1.", "x=(y−1)/2"),
                             ("y∝x, y=15 when x=5 → y when x=8?", "24")],
                        ),
                    ],
                },
                {
                    "title": "Sequences and Series",
                    "notes": [
                        _n(
                            "Number Patterns, Arithmetic Sequences and Series, nth Term and Sum",
                            "AP: constant difference d.",
                            "Find nth term and sum of AP.",
                            "aₙ=a+(n−1)d; Sₙ=n/2[2a+(n−1)d].\n"
                            "2,5,8... 10th = 29; S₁₀ = 155.",
                            "Use AP formulas.",
                            [("10th of 4,7,10...?", "31"),
                             ("Sum first 10 of 2,5,8...?", "155")],
                        ),
                        _n(
                            "Geometric Sequences and Series, nth Term and Sum",
                            "GP: constant ratio r.",
                            "Find nth term and sum of GP.",
                            "aₙ=a rⁿ⁻¹; Sₙ=a(rⁿ−1)/(r−1).\n"
                            "3,6,12... 5th = 48.",
                            "Multiply by r each step.",
                            [("5th of 3,6,12...?", "48"),
                             ("Sum first 5 of 1,2,4,8...?", "31")],
                        ),
                    ],
                },
                {
                    "title": "Vectors II",
                    "notes": [
                        _n(
                            "Vector Geometry, Position Vectors, Ratios and Geometric Applications",
                            "Position vectors and ratio division.",
                            "Use position vectors, ratio division and geometric proofs.",
                            "AB = OB−OA.\n"
                            "OP=(nOA+mOB)/(m+n) for ratio m:n.\n"
                            "A(1,2), B(7,8), ratio 1:2 → P=(3,4).\n"
                            "Collinear if vectors are parallel.",
                            "AB=OB−OA; ratio weighted average.",
                            [("A(2,1), B(8,7) → AB?", "(6,6)"),
                             ("Midpoint (2,4),(6,8)?", "(4,6)")],
                        ),
                    ],
                },
                {
                    "title": "Binomial Expansion",
                    "notes": [
                        _n(
                            "Binomial Theorem, Pascal's Triangle, Expanding Expressions and Finding Specific Terms",
                            "Coefficients from Pascal or nCr.",
                            "Expand binomials and find specific terms.",
                            "(a+b)ⁿ = Σ C(n,k) aⁿ⁻ᵏ bᵏ.\n"
                            "Pascal: 1; 1 1; 1 2 1; 1 3 3 1; 1 4 6 4 1.\n"
                            "(x+2)³ = x³+6x²+12x+8.\n"
                            "C(n,k) = n!/[k!(n−k)!].\n"
                            "3rd term of (1+x)⁵ = 10x².",
                            "Use Pascal or nCr.",
                            [("Expand (x+1)⁴.", "x⁴+4x³+6x²+4x+1"),
                             ("Coeff x² in (1+x)⁵?", "10")],
                        ),
                    ],
                },
                {
                    "title": "Probability",
                    "notes": [
                        _n(
                            "Probability Scale, Sample Spaces, Events, Mutually Exclusive, Independent Events and Tree Diagrams",
                            "P(E) = favourable/total; ranges 0–1.",
                            "Calculate probabilities; use trees; apply OR/AND rules.",
                            "P(even die)=1/2.\n"
                            "Mutually exclusive: P(A or B)=P(A)+P(B).\n"
                            "Independent: P(A and B)=P(A)×P(B).\n"
                            "P(not E)=1−P(E).\n"
                            "Trees: multiply along branches, add across.",
                            "OR adds, AND multiplies, complement 1−P.",
                            [("P(6)?", "1/6"),
                             ("Two coins both heads?", "1/4"),
                             ("P(not 4)?", "5/6")],
                        ),
                    ],
                },
                {
                    "title": "Compound Proportions and Rates of Work",
                    "notes": [
                        _n(
                            "Compound Ratios, Direct and Inverse Proportions, Rates of Work and Combined Work Problems",
                            "Combines direct/inverse proportions and rates of work.",
                            "Solve compound proportion and combined work.",
                            "Workers × days = constant: 6×10 = 15×d → d=4.\n"
                            "Combined rate: 1/6 + 1/3 = 1/2 → 2 h.\n"
                            "Formula: time = 1/(1/t₁+1/t₂).",
                            "Inverse: workers×days constant; add rates for combined work.",
                            [("4 taps 9 h → 6 taps?", "6 h"),
                             ("A 12 h, B 6 h together?", "4 h")],
                        ),
                    ],
                },
            ],
        },
        # ================================================================
        # FORM 4
        # ================================================================
        {
            "title": "Form 4 - Transformations, Loci, Trigonometry III, Calculus and Statistics",
            "subtopics": [
                {
                    "title": "Matrices and Transformations",
                    "notes": [
                        _n(
                            "Matrix Transformations, Identity Matrices, Inverse Transformations, Reflection, Rotation, Enlargement, Translation and Combined Transformations",
                            "Matrices represent plane transformations.",
                            "Use matrices for transformations and combine them.",
                            "Reflection x-axis [[1,0],[0,−1]]; y-axis [[−1,0],[0,1]].\n"
                            "Rot 90°ccw [[0,−1],[1,0]]; 180° [[−1,0],[0,−1]].\n"
                            "Enlargement k [[k,0],[0,k]].\n"
                            "Identity [[1,0],[0,1]].\n"
                            "Translation = vector add.\n"
                            "Combined: multiply matrices in order.",
                            "Each transformation has 2×2 matrix; multiply by position vector.",
                            [("Reflect (5,2) y-axis?", "(−5,2)"),
                             ("Enlarge (3,4) k=2?", "(6,8)")],
                        ),
                    ],
                },
                {
                    "title": "Statistics II",
                    "notes": [
                        _n(
                            "Grouped Data, Frequency Distributions, Mean of Grouped Data",
                            "Mean uses class midpoints.",
                            "Compute mean from frequency tables.",
                            "MEAN = Σfx / Σf.\n"
                            "Classes 10-19,20-29,30-39 f=3,7,5 → mean ≈25.83.",
                            "Σfx/Σf using midpoints.",
                            [("Midpoint of 40-49?", "44.5"),
                             ("Mean if Σfx=300,Σf=12?", "25")],
                        ),
                        _n(
                            "Median, Mode, Cumulative Frequency and Quartiles",
                            "Median class from cumulative frequency; quartiles split data.",
                            "Find median class, compute median, quartiles and mode.",
                            "Median = L + [(N/2−cf)/f]×c.\n"
                            "N=15 → N/2=7.5 → median class 20-29.\n"
                            "Q₁ at N/4, Q₂ N/2, Q₃ 3N/4.\n"
                            "Mode: highest frequency class.",
                            "Median = L + [(N/2−cf)/f]×c.",
                            [("N=40 → N/2?", "20"),
                             ("Q₁ position for N=40?", "10")],
                        ),
                        _n(
                            "Histograms and Ogives",
                            "Ogive: cumulative frequency curve; histogram: frequency = area.",
                            "Draw and read ogive/histogram.",
                            "Ogive: upper class boundary vs cumulative frequency; median at N/2.\n"
                            "Histogram: frequency density = frequency/class width.",
                            "Ogive gives median; hist area = frequency.",
                            [("Median read at?", "N/2"),
                             ("Frequency density = ?", "f ÷ class width")],
                        ),
                    ],
                },
                {
                    "title": "Loci",
                    "notes": [
                        _n(
                            "Meaning of Loci, Perpendicular Bisectors, Angle Bisectors, Equidistant Points, Intersections and Practical Constructions",
                            "Locus = set of points satisfying a condition.",
                            "Describe and construct loci and intersections.",
                            "Circle: distance r from P.\n"
                            "Perp bisector: equidistant from two points.\n"
                            "Angle bisector: equidistant from two lines.\n"
                            "Parallel lines: fixed distance from a line.\n"
                            "Intersection = satisfying both.",
                            "Circle, perp bisector, angle bisector, parallel lines.",
                            [("Equidistant from A and B?", "Perpendicular bisector"),
                             ("4 cm from P?", "Circle radius 4 cm")],
                        ),
                    ],
                },
                {
                    "title": "Trigonometry III",
                    "notes": [
                        _n(
                            "Bearings, Angles of Elevation, Angles of Depression, 3D Trigonometry, Sine and Cosine Rules and Applications",
                            "Bearings give direction; elevation/depression measure vertical angles.",
                            "Solve bearing problems; compute elevation/depression; 3D trig.",
                            "Bearings clockwise from North, 3 digits.\n"
                            "Back bearing = forward ± 180°.\n"
                            "Elevation: angle up; depression: angle down.\n"
                            "Observer 20 m, elevation 30° → height 20 tan30° ≈ 11.55 m.\n"
                            "3D: right triangles in space; sine/cosine rules for general triangles.",
                            "Bearings clockwise from North; tanθ = opp/adj for heights.",
                            [("SE as 3 digits?", "135°"),
                             ("Observer 10 m, elev 45° → height?", "10 m")],
                        ),
                    ],
                },
                {
                    "title": "Three-Dimensional Geometry",
                    "notes": [
                        _n(
                            "3D Coordinates, Lengths in Space, Angles in 3D, Lines and Planes, Distance Between Points",
                            "3D coordinates extend to (x,y,z); distance uses Pythagoras.",
                            "Find distances and angles in 3D.",
                            "d=√[(x₂−x₁)²+(y₂−y₁)²+(z₂−z₁)²].\n"
                            "(0,0,0) to (2,3,6) → 7.\n"
                            "Space diagonal √(l²+w²+h²).",
                            "Three squared differences.",
                            [("Distance (1,2,2) to (4,6,14)?", "13"),
                             ("Space diagonal 3?", "3√3≈5.20")],
                        ),
                    ],
                },
                {
                    "title": "Longitudes and Latitudes",
                    "notes": [
                        _n(
                            "Latitude, Longitude, Great Circles, Small Circles, Time Differences, Distance Along Equator and Meridian",
                            "Define positions and distances on Earth.",
                            "Compute distances along meridian, equator, parallel and time differences.",
                            "1° latitude ≈ 111 km; 1° equator ≈ 111 km.\n"
                            "Parallel distance = Δlong × 111 × cos(lat).\n"
                            "Great circles: equator and meridians; small circles: parallels.\n"
                            "15° longitude = 1 hour; East ahead.\n"
                            "0° to 10°N = 1110 km.",
                            "111 km per degree; cos(lat) on parallels; 15°=1 hour.",
                            [("5°N to 15°N distance?", "1110 km"),
                             ("Time diff 0° and 45°E?", "3 h")],
                        ),
                    ],
                },
                {
                    "title": "Linear Programming",
                    "notes": [
                        _n(
                            "Linear Inequalities, Graphical Representation, Feasible Regions, Constraints, Objective Functions, Maximum and Minimum Values",
                            "Optimise objective subject to inequalities.",
                            "Form constraints, graph feasible region and optimise.",
                            "Variables → inequalities → graph → test corners.\n"
                            "Maximise P=3x+2y with x+y≤4, x,y≥0.\n"
                            "Corners (0,0)→0, (4,0)→12, (0,4)→8, (2,2)→10; max 12 at (4,0).",
                            "Graph constraints; optimum at a corner point.",
                            [("Why corner points?", "Optimum at vertex."),
                             ("Max P=x+2y, x+y≤6?", "12 at (0,6)")],
                        ),
                    ],
                },
                {
                    "title": "Differentiation",
                    "notes": [
                        _n(
                            "Limits Introduction, Derivatives, Differentiation Rules, Gradient of a Curve",
                            "Differentiation measures rate of change and curve gradient.",
                            "Differentiate polynomials and find gradients.",
                            "y=xⁿ → dy/dx = nxⁿ⁻¹.\n"
                            "y=3x² → 6x; y=5x³+2x → 15x²+2.\n"
                            "y=x² at x=2 → slope 4.",
                            "Power rule nxⁿ⁻¹.",
                            [("dy/dx of 5x³?", "15x²"),
                             ("dy/dx of 4x+7?", "4")],
                        ),
                        _n(
                            "Stationary Points, Maximum and Minimum Points and Applications",
                            "Stationary at dy/dx=0; second derivative classifies.",
                            "Find max/min and solve application problems.",
                            "y=x²−4x → x=2, y=−4 (min).\n"
                            "d²y/dx²>0 min, <0 max.\n"
                            "velocity=ds/dt; acceleration=dv/dt.",
                            "dy/dx=0; d²y/dx² classifies.",
                            [("Stationary of y=x²−6x?", "x=3, y=−9 min")],
                        ),
                    ],
                },
                {
                    "title": "Area Approximation",
                    "notes": [
                        _n(
                            "Estimating Areas, Trapezium Rule, Approximation Using Strips and Error in Approximation",
                            "Areas under curves can be approximated using strips.",
                            "Estimate areas with trapezium rule and discuss errors.",
                            "Area ≈ ½h[y₀+2(y₁+...+yₙ₋₁)+yₙ].\n"
                            "y=x² 0–2 with h=1 → 3.\n"
                            "Smaller h → better accuracy.",
                            "Trapezium rule sums strips; smaller h improves accuracy.",
                            [("Formula?", "½h[y₀+2Σinterior+yₙ]"),
                             ("h=0.5 over 0–2 → strips?", "4")],
                        ),
                    ],
                },
                {
                    "title": "Integration",
                    "notes": [
                        _n(
                            "Antiderivatives, Integration Rules, Definite Integrals, Area Under Curves and Applications",
                            "Integration reverses differentiation; used for area under curves.",
                            "Find indefinite and definite integrals; compute areas.",
                            "∫xⁿ dx = xⁿ⁺¹/(n+1)+c.\n"
                            "∫3x² dx = x³+c.\n"
                            "∫[a to b] f(x)dx = F(b)−F(a).\n"
                            "∫[0 to 2] x² dx = 8/3 ≈ 2.67.\n"
                            "Area = ∫[a to b] y dx.",
                            "Raise power, divide; definite via F(b)−F(a).",
                            [("∫4x³ dx?", "x⁴+c"),
                             ("Area y=x 0–3?", "4.5 square units")],
                        ),
                    ],
                },
            ],
        },
    ],
}