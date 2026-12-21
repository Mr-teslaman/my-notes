# backend/notes/management/commands/content/mathematics.py

SUBJECT = {
    "name": "Mathematics",
    "icon": "📐",
    "description": "Number, algebra, geometry, trigonometry, calculus and statistics for Kenyan secondary school (Forms 1–4).",
    "topics": [
        # =====================================================================
        # FORM 1
        # =====================================================================
        {
            "title": "Form 1 - Numbers and Operations",
            "subtopics": [
                {
                    "title": "Natural Numbers",
                    "notes": [
                        {
                            "title": "Place Value, Reading and Rounding Numbers",
                            "introduction": "Natural numbers are the counting numbers 1, 2, 3, ... . Every digit in a number has a place value and a total value.",
                            "objectives": "By the end, you should identify place and total value, read and write large numbers, round numbers to a given place, and distinguish odd/even and prime/composite numbers.",
                            "content": (
                                "PLACE VALUE CHART (example 4 738 215):\n"
                                "Millions | Hundred-thousands | Ten-thousands | Thousands | Hundreds | Tens | Ones\n"
                                "   4     |        7          |      3        |     8     |    2     |  1   |  5\n\n"
                                "Total value of a digit = digit × its place value.\n"
                                "Example: In 4 738 215 the digit 7 has place value 100 000 and total value 700 000.\n\n"
                                "READING: 4 738 215 is read 'four million, seven hundred thirty-eight thousand, two hundred fifteen'.\n\n"
                                "ROUNDING: Look at the digit immediately to the right of the target place. If it is 5 or more, round up; otherwise keep.\n"
                                "Example: 4 738 215 rounded to nearest thousand = 4 738 000 (hundreds digit 2 < 5).\n\n"
                                "ODD / EVEN: Even numbers end in 0, 2, 4, 6, 8; odd end in 1, 3, 5, 7, 9.\n"
                                "PRIME: has exactly two factors (1 and itself): 2, 3, 5, 7, 11, 13, ...\n"
                                "COMPOSITE: has more than two factors: 4, 6, 8, 9, 10, ...\n"
                                "Note: 1 is neither prime nor composite."
                            ),
                            "summary": "Place value gives a digit its worth; rounding depends on the next digit; primes have exactly two factors.",
                            "questions": [
                                ("What is the total value of 6 in 5 604 321?", "6 000 000"),
                                ("Round 48 372 to the nearest hundred.", "48 400"),
                                ("Is 91 prime or composite?", "Composite (7 × 13)"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Factors and Divisibility",
                    "notes": [
                        {
                            "title": "Factors, Prime Factors and Factor Trees",
                            "introduction": "A factor divides a number exactly with no remainder. Prime factors are factors that are themselves prime.",
                            "objectives": "Find factors, express numbers as products of prime factors using factor trees, and write factors in power form.",
                            "content": (
                                "FACTORS of 12: 1, 2, 3, 4, 6, 12.\n\n"
                                "FACTOR TREE for 36:\n"
                                "        36\n"
                                "       /  \\\n"
                                "      4    9\n"
                                "     / \\  / \\\n"
                                "    2  2 3  3\n\n"
                                "Prime factorization: 36 = 2 × 2 × 3 × 3 = 2² × 3².\n\n"
                                "POWER FORM: a × a × a = a³. Example: 2 × 2 × 2 × 5 = 2³ × 5.\n\n"
                                "Prime factors of 60: 60 = 2 × 2 × 3 × 5 = 2² × 3 × 5."
                            ),
                            "summary": "Factor trees break a number down to prime factors, which are written compactly in power form.",
                            "questions": [
                                ("Express 72 as a product of prime factors in power form.", "2³ × 3²"),
                                ("List all factors of 18.", "1, 2, 3, 6, 9, 18"),
                            ],
                        },
                        {
                            "title": "Divisibility Tests",
                            "introduction": "Divisibility tests let you check quickly whether a number is divisible by another without long division.",
                            "objectives": "Apply divisibility rules for 2, 3, 4, 5, 6, 8, 9, 10 and 11.",
                            "content": (
                                "2  → last digit even (0,2,4,6,8)\n"
                                "3  → sum of digits divisible by 3\n"
                                "4  → last two digits form a number divisible by 4\n"
                                "5  → last digit 0 or 5\n"
                                "6  → divisible by both 2 and 3\n"
                                "8  → last three digits divisible by 8\n"
                                "9  → sum of digits divisible by 9\n"
                                "10 → last digit 0\n"
                                "11 → difference between sum of alternate digits is 0 or a multiple of 11\n\n"
                                "Example: Is 3 564 divisible by 4? Last two digits 64; 64 ÷ 4 = 16, so yes.\n"
                                "Example: Is 4 587 divisible by 3? 4+5+8+7 = 24; 24 ÷ 3 = 8, so yes."
                            ),
                            "summary": "Each divisor has a quick digit-based test; for 6 check 2 and 3 together.",
                            "questions": [
                                ("Is 7 812 divisible by 9?", "Yes (7+8+1+2 = 18)"),
                                ("Is 1 320 divisible by 8?", "Yes (320 ÷ 8 = 40)"),
                            ],
                        },
                        {
                            "title": "GCD (HCF) and LCM",
                            "introduction": "The greatest common divisor (GCD/HCF) is the largest number that divides two or more numbers. The least common multiple (LCM) is the smallest number divisible by them.",
                            "objectives": "Find HCF and LCM by listing and by prime factorization, and solve word problems.",
                            "content": (
                                "METHOD 1 (listing) for 12 and 18:\n"
                                "Factors of 12: 1, 2, 3, 4, 6, 12\n"
                                "Factors of 18: 1, 2, 3, 6, 9, 18\n"
                                "HCF = 6\n\n"
                                "Multiples of 12: 12, 24, 36, 48, ...\n"
                                "Multiples of 18: 18, 36, 54, ...\n"
                                "LCM = 36\n\n"
                                "METHOD 2 (prime factorization):\n"
                                "12 = 2² × 3     18 = 2 × 3²\n"
                                "HCF = product of COMMON primes with LOWEST power = 2 × 3 = 6\n"
                                "LCM = product of ALL primes with HIGHEST power = 2² × 3² = 36\n\n"
                                "WORD PROBLEM: Two bells ring every 12 and 18 minutes. They next ring together after LCM = 36 minutes."
                            ),
                            "summary": "HCF uses common primes with lowest powers; LCM uses all primes with highest powers.",
                            "questions": [
                                ("Find the HCF of 24 and 36.", "12"),
                                ("Find the LCM of 8 and 12.", "24"),
                                ("Two taps fill a tank in 6 h and 8 h. If opened together, after how long do they next coincide in filling cycles? (LCM)", "24 h"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Integers",
                    "notes": [
                        {
                            "title": "Operations with Integers",
                            "introduction": "Integers include positive numbers, negative numbers and zero. They are shown on a number line.",
                            "objectives": "Add, subtract, multiply and divide integers and apply order of operations.",
                            "content": (
                                "NUMBER LINE:\n"
                                "... -3  -2  -1   0   1   2   3 ...\n"
                                "Moving right = add; moving left = subtract.\n\n"
                                "ADDITION/SUBTRACTION:\n"
                                "+3 + (-5) = -2\n"
                                "-4 - (-6) = -4 + 6 = 2\n\n"
                                "MULTIPLICATION/DIVISION SIGN RULES:\n"
                                "(+) × (+) = (+)   (-) × (-) = (+)\n"
                                "(+) × (-) = (-)   (-) × (+) = (-)\n"
                                "Same rule for division.\n\n"
                                "ORDER OF OPERATIONS (BODMAS): Brackets, Of, Division, Multiplication, Addition, Subtraction.\n"
                                "Example: 6 + 2 × (-3) = 6 - 6 = 0\n"
                                "Example: (-2)² = 4 but -2² = -4 (bracket matters)."
                            ),
                            "summary": "Use the number line for direction; like signs multiply to positive, unlike signs to negative.",
                            "questions": [
                                ("Evaluate -7 + 12 - (-5).", "10"),
                                ("Evaluate (-3) × (-4) ÷ (-2).", "-6"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Fractions and Decimals",
                    "notes": [
                        {
                            "title": "Fractions: Types and Operations",
                            "introduction": "A fraction represents part of a whole, written a/b with b ≠ 0. Types include proper, improper and mixed numbers.",
                            "objectives": "Classify fractions, simplify, convert, and perform all four operations.",
                            "content": (
                                "TYPES:\n"
                                "Proper: numerator < denominator (3/4)\n"
                                "Improper: numerator ≥ denominator (7/4)\n"
                                "Mixed: whole + proper (1¾)\n\n"
                                "EQUIVALENT: multiply/divide top and bottom by same number. 2/3 = 4/6 = 6/9.\n"
                                "SIMPLIFY: divide by HCF. 12/18 ÷ 6/6 = 2/3.\n\n"
                                "ADD/SUBTRACT: find LCM of denominators.\n"
                                "1/2 + 1/3 = 3/6 + 2/6 = 5/6\n\n"
                                "MULTIPLY: top × top, bottom × bottom.\n"
                                "2/3 × 3/4 = 6/12 = 1/2\n\n"
                                "DIVIDE: multiply by the reciprocal.\n"
                                "2/3 ÷ 4/5 = 2/3 × 5/4 = 10/12 = 5/6\n\n"
                                "MIXED NUMBERS: 2½ = 5/2; 7/3 = 2⅓."
                            ),
                            "summary": "Common denominator for add/subtract; reciprocal for division; HCF for simplification.",
                            "questions": [
                                ("Simplify 18/24.", "3/4"),
                                ("Evaluate 3/4 - 1/6.", "7/12"),
                                ("Evaluate 2½ ÷ 1¼.", "2"),
                            ],
                        },
                        {
                            "title": "Decimals and Recurring Decimals",
                            "introduction": "Decimals use place values tenths, hundredths, thousandths. Recurring decimals repeat a digit or block.",
                            "objectives": "Convert between fractions and decimals, perform decimal operations, round and identify recurring decimals.",
                            "content": (
                                "PLACE VALUES: 0.375 → 3 tenths, 7 hundredths, 5 thousandths.\n\n"
                                "FRACTION → DECIMAL: divide numerator by denominator. 3/4 = 0.75\n"
                                "DECIMAL → FRACTION: write over place value then simplify. 0.125 = 125/1000 = 1/8\n\n"
                                "OPERATIONS: align decimal points for add/subtract; count decimal places for multiply.\n"
                                "0.3 × 0.4 = 0.12 (1 + 1 = 2 decimal places)\n\n"
                                "ROUNDING: 3.4567 to 2 d.p. = 3.46 (next digit 6 ≥ 5).\n\n"
                                "RECURRING DECIMALS:\n"
                                "1/3 = 0.333... = 0.3̇\n"
                                "1/7 = 0.142857142857... = 0.1̇42857̇"
                            ),
                            "summary": "Align points for add/subtract, count places for multiply; recurring decimals repeat forever.",
                            "questions": [
                                ("Convert 5/8 to a decimal.", "0.625"),
                                ("Express 0.36 as a fraction in simplest form.", "9/25"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Squares, Square Roots and Algebraic Expressions",
                    "notes": [
                        {
                            "title": "Squares and Square Roots",
                            "introduction": "A square number is the product of a number with itself. The square root reverses this.",
                            "objectives": "Identify perfect squares, find square roots and estimate square roots.",
                            "content": (
                                "SQUARES: 1²=1, 2²=4, 3²=9, 4²=16, 5²=25, 6²=36, 7²=49, 8²=64, 9²=81, 10²=100\n"
                                "PERFECT SQUARES end in 0,1,4,5,6,9.\n\n"
                                "SQUARE ROOT: √36 = 6 because 6 × 6 = 36.\n\n"
                                "ESTIMATION: √50 is between √49=7 and √64=8; closer to 7, ≈ 7.1.\n"
                                "√200 is between √196=14 and √225=15, ≈ 14.1."
                            ),
                            "summary": "Perfect squares have exact integer roots; estimate non-perfect roots between nearby squares.",
                            "questions": [
                                ("Find √144.", "12"),
                                ("Estimate √30 to one decimal place.", "5.5"),
                            ],
                        },
                        {
                            "title": "Algebraic Expressions",
                            "introduction": "Algebra uses letters for numbers. An expression combines variables, constants and operations.",
                            "objectives": "Identify terms and coefficients, simplify, expand brackets, substitute and factorize.",
                            "content": (
                                "TERMS & COEFFICIENTS in 5x + 3y - 7:\n"
                                "Terms: 5x, 3y, -7. Coefficients: 5 (of x), 3 (of y). Constant: -7.\n\n"
                                "LIKE TERMS have same variable part: 3x and 5x are like; 3x and 3y are unlike.\n"
                                "SIMPLIFY: 4x + 2y - x + 3y = 3x + 5y\n\n"
                                "EXPAND BRACKETS: a(b + c) = ab + ac\n"
                                "2(3x - 4) = 6x - 8\n"
                                "(x + 2)(x + 3) = x² + 5x + 6\n\n"
                                "SUBSTITUTION: if x = 4, then 2x + 1 = 2(4) + 1 = 9.\n\n"
                                "FACTORIZATION: common factor out.\n"
                                "6x + 9 = 3(2x + 3)\n"
                                "x² + 5x + 6 = (x + 2)(x + 3)"
                            ),
                            "summary": "Collect like terms, expand using distributive law, factorize by common factors or quadratics.",
                            "questions": [
                                ("Simplify 7a - 3b + 2a + b.", "9a - 2b"),
                                ("Expand 3(2x - 5).", "6x - 15"),
                                ("Factorize x² - 9.", "(x - 3)(x + 3)"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Rates, Ratio, Percentage and Proportion",
                    "notes": [
                        {
                            "title": "Ratio, Rate, Percentage and Proportion",
                            "introduction": "Ratio compares quantities of the same kind; rate compares different kinds; percentage is out of 100; proportion is equality of ratios.",
                            "objectives": "Simplify ratios, calculate rates and percentages, and solve direct proportion problems.",
                            "content": (
                                "RATIO: 12 : 18 = 2 : 3 (divide by HCF 6).\n"
                                "Equivalent ratios: 2 : 3 = 4 : 6 = 6 : 9.\n\n"
                                "RATE: 240 km in 4 h = 60 km/h.\n\n"
                                "PERCENTAGE: 15% of 240 = (15/100) × 240 = 36.\n"
                                "Percentage increase: ((new - old)/old) × 100%.\n"
                                "Example: 40 → 50 is (10/40) × 100% = 25% increase.\n\n"
                                "DIRECT PROPORTION: if y ∝ x then y = kx.\n"
                                "Example: 5 pens cost KSh 75; 8 pens cost (75/5) × 8 = KSh 120."
                            ),
                            "summary": "Simplify ratios by HCF; percentage = part/whole × 100; direct proportion scales by a constant.",
                            "questions": [
                                ("Simplify 24 : 36.", "2 : 3"),
                                ("A car travels 180 km in 2.5 h. Find its speed.", "72 km/h"),
                                ("A price rises from 80 to 92. Find the percentage increase.", "15%"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Measurement: Length, Area, Volume, Mass, Time",
                    "notes": [
                        {
                            "title": "Length, Perimeter and Area",
                            "introduction": "Length measures distance; perimeter is the boundary length; area is surface covered.",
                            "objectives": "Convert metric units and calculate perimeters and areas of common plane shapes.",
                            "content": (
                                "LENGTH UNITS: 10 mm = 1 cm; 100 cm = 1 m; 1000 m = 1 km.\n\n"
                                "PERIMETER:\n"
                                "Rectangle: P = 2(l + w)\n"
                                "Square: P = 4s\n"
                                "Triangle: P = a + b + c\n\n"
                                "AREA:\n"
                                "Square: A = s²\n"
                                "Rectangle: A = l × w\n"
                                "Triangle: A = ½ × base × height\n"
                                "Parallelogram: A = base × height\n"
                                "Trapezium: A = ½(a + b)h\n\n"
                                "DRAWING (triangle):\n"
                                "      /|\\\n"
                                "     / | \\\n"
                                "    /__|__\\\n"
                                "       h  (height perpendicular to base)\n\n"
                                "Example: Triangle base 10 cm, height 6 cm → A = ½ × 10 × 6 = 30 cm²."
                            ),
                            "summary": "Convert with powers of 10; area of triangle = ½bh; trapezium = ½(a+b)h.",
                            "questions": [
                                ("Find the area of a triangle with base 8 cm and height 5 cm.", "20 cm²"),
                                ("A rectangle is 7 m by 4 m. Find its perimeter.", "22 m"),
                            ],
                        },
                        {
                            "title": "Volume, Capacity, Mass and Density",
                            "introduction": "Volume is space occupied; capacity is the amount a container holds; density is mass per unit volume.",
                            "objectives": "Convert volume/capacity units and compute volume, density and mass.",
                            "content": (
                                "VOLUME UNITS: 1000 mm³ = 1 cm³; 1 000 000 cm³ = 1 m³; 1 L = 1000 cm³; 1 m³ = 1000 L.\n\n"
                                "VOLUME:\n"
                                "Cube: V = s³\n"
                                "Cuboid: V = l × w × h\n\n"
                                "MASS UNITS: 1000 mg = 1 g; 1000 g = 1 kg; 1000 kg = 1 tonne.\n\n"
                                "DENSITY: density = mass ÷ volume (g/cm³ or kg/m³).\n"
                                "Example: mass 200 g, volume 50 cm³ → density = 4 g/cm³.\n\n"
                                "WEIGHT: W = mg (g ≈ 10 m/s²); weight is a force in newtons."
                            ),
                            "summary": "1 L = 1000 cm³; V of cuboid = lwh; density = mass/volume.",
                            "questions": [
                                ("Find the volume of a cuboid 6 cm × 4 cm × 3 cm.", "72 cm³"),
                                ("A metal has mass 450 g and volume 90 cm³. Find its density.", "5 g/cm³"),
                            ],
                        },
                        {
                            "title": "Time",
                            "introduction": "Time is measured in seconds, minutes, hours and days; clocks show 12-hour or 24-hour time.",
                            "objectives": "Convert time units, convert between 12-hour and 24-hour clocks, and calculate time intervals.",
                            "content": (
                                "UNITS: 60 s = 1 min; 60 min = 1 h; 24 h = 1 day.\n\n"
                                "12-HOUR ↔ 24-HOUR:\n"
                                "3:45 p.m. → 15:45\n"
                                "09:20 → 9:20 a.m.\n"
                                "12:00 midnight → 00:00; 12:00 noon → 12:00.\n\n"
                                "TIME INTERVAL: From 08:40 to 11:15 = 2 h 35 min.\n\n"
                                "TIMETABLE: A bus leaves 07:30 and arrives 10:45 → journey = 3 h 15 min.\n\n"
                                "TIME ZONES: Earth rotates 360° in 24 h → 15° per hour."
                            ),
                            "summary": "Add 12 to p.m. hours for 24-hour time; 15° longitude = 1 hour difference.",
                            "questions": [
                                ("Convert 6:30 p.m. to 24-hour time.", "18:30"),
                                ("A lesson starts at 09:15 and lasts 1 h 40 min. When does it end?", "10:55"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Linear Equations and Commercial Arithmetic",
                    "notes": [
                        {
                            "title": "Linear Equations",
                            "introduction": "A linear equation has a variable with power one. Solving means isolating the variable.",
                            "objectives": "Solve equations with brackets and fractions, and form equations from word problems.",
                            "content": (
                                "SIMPLE: 3x + 5 = 20 → 3x = 15 → x = 5.\n\n"
                                "WITH BRACKETS: 2(x - 3) = 10 → 2x - 6 = 10 → 2x = 16 → x = 8.\n\n"
                                "WITH FRACTIONS: x/2 + x/3 = 5. Multiply by LCM 6: 3x + 2x = 30 → 5x = 30 → x = 6.\n\n"
                                "WORD PROBLEM: The sum of a number and 7 is 19.\n"
                                "Let the number be x: x + 7 = 19 → x = 12.\n\n"
                                "CHECK: substitute the answer back into the original equation."
                            ),
                            "summary": "Do the same operation on both sides; clear fractions by multiplying by the LCM.",
                            "questions": [
                                ("Solve 4x - 7 = 21.", "x = 7"),
                                ("Solve x/4 + 2 = 5.", "x = 12"),
                            ],
                        },
                        {
                            "title": "Commercial Arithmetic",
                            "introduction": "Commercial arithmetic covers profit, loss, discount, commission, simple interest and currency exchange.",
                            "objectives": "Calculate profit/loss, discounts, commission, simple interest and currency conversions.",
                            "content": (
                                "PROFIT = Selling Price - Cost Price; LOSS = Cost Price - Selling Price.\n"
                                "Percentage profit = (profit/CP) × 100%.\n"
                                "Example: CP 400, SP 500 → profit 100 → %profit = 25%.\n\n"
                                "DISCOUNT: reduction on marked price.\n"
                                "Discount = rate × marked price. SP = marked price - discount.\n"
                                "Example: 20% off KSh 1 500 = KSh 300; pay KSh 1 200.\n\n"
                                "COMMISSION = rate × sales value.\n"
                                "Example: 5% on sales of KSh 40 000 = KSh 2 000.\n\n"
                                "SIMPLE INTEREST: I = (P × R × T)/100\n"
                                "P = principal, R = rate % per year, T = time in years.\n"
                                "Example: P = 10 000, R = 8%, T = 3 → I = (10000×8×3)/100 = KSh 2 400.\n"
                                "Amount A = P + I.\n\n"
                                "CURRENCY: multiply by the exchange rate.\n"
                                "Example: $50 at KSh 130/$ = KSh 6 500."
                            ),
                            "summary": "I = PRT/100; profit/loss measured against cost price; discount against marked price.",
                            "questions": [
                                ("Find simple interest on KSh 20 000 at 5% for 4 years.", "KSh 4 000"),
                                ("An item marked KSh 800 is discounted 15%. Find the selling price.", "KSh 680"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Coordinates, Graphs, Angles and Constructions",
                    "notes": [
                        {
                            "title": "Coordinates and Linear Graphs",
                            "introduction": "The Cartesian plane uses an x-axis (horizontal) and y-axis (vertical) to locate points as ordered pairs (x, y).",
                            "objectives": "Plot points, draw linear graphs and read values from graphs.",
                            "content": (
                                "AXES SKETCH:\n"
                                "    y\n"
                                "    ↑\n"
                                "  3 |      •(2,3)\n"
                                "  2 |\n"
                                "  1 |  •(1,1)\n"
                                "  0 +---------→ x\n"
                                "    1  2  3\n\n"
                                "ORIGIN = (0,0). Quadrants: I (+,+), II (-,+), III (-,-), IV (+,-).\n\n"
                                "LINEAR GRAPH y = mx + c:\n"
                                "m = gradient (slope), c = y-intercept.\n"
                                "Example: y = 2x + 1. At x = 0, y = 1; at x = 2, y = 5. Plot (0,1) and (2,5), join with a straight line.\n\n"
                                "GRADIENT = rise/run = (y₂ - y₁)/(x₂ - x₁)."
                            ),
                            "summary": "Plot (x, y) points; a straight line has equation y = mx + c.",
                            "questions": [
                                ("Plot (0,1) and (2,5). Find the gradient.", "m = 2"),
                                ("What is the y-intercept of y = 3x - 2?", "-2"),
                            ],
                        },
                        {
                            "title": "Angles and Plane Figures",
                            "introduction": "An angle is formed where two rays meet. Plane figures have properties of sides and angles.",
                            "objectives": "Identify angle types, use angle properties and apply triangle/quadrilateral properties.",
                            "content": (
                                "TYPES: acute < 90°; right = 90°; obtuse 90°–180°; straight = 180°; reflex > 180°.\n\n"
                                "ANGLE RULES:\n"
                                "Angles on a straight line sum to 180°.\n"
                                "Angles at a point sum to 360°.\n"
                                "Vertically opposite angles are equal.\n"
                                "Corresponding angles on parallel lines are equal (F-shape).\n"
                                "Alternate angles are equal (Z-shape).\n"
                                "Co-interior angles sum to 180° (C-shape).\n\n"
                                "TRIANGLES: interior angles sum to 180°.\n"
                                "Types: equilateral (all 60°), isosceles (two equal angles), scalene.\n"
                                "Exterior angle = sum of the two opposite interior angles.\n\n"
                                "QUADRILATERALS: interior angles sum to 360°.\n"
                                "Parallelogram: opposite angles equal, co-interior supplementary.\n"
                                "Rectangle: all 90°. Rhombus: all sides equal.\n\n"
                                "DRAWING:\n"
                                "   A______B\n"
                                "   |      |\n"
                                "   |      |   rectangle ABCD\n"
                                "   D______C"
                            ),
                            "summary": "Straight line 180°, point 360°, triangle 180°, quadrilateral 360°.",
                            "questions": [
                                ("Two angles on a straight line are 45° and x. Find x.", "135°"),
                                ("A triangle has angles 50° and 60°. Find the third.", "70°"),
                            ],
                        },
                        {
                            "title": "Geometric Constructions, Scale Drawing and Common Solids",
                            "introduction": "Constructions use a ruler and compasses. Scale drawing represents real objects at a reduced/enlarged ratio. Solids are 3-D shapes with faces, edges and vertices.",
                            "objectives": "Construct angles, bisectors and triangles; use scale; identify properties of common solids.",
                            "content": (
                                "CONSTRUCTIONS:\n"
                                "• Measuring/constructing angles with a protractor.\n"
                                "• Perpendicular bisector of AB: draw arcs of equal radius from A and B above and below, join intersections.\n"
                                "• Angle bisector: from vertex, draw arc cutting both arms, then equal arcs from those cuts; join vertex to intersection.\n"
                                "• Constructing a triangle from given sides or angles.\n\n"
                                "SCALE: 1 : 50 000 means 1 cm represents 50 000 cm = 0.5 km.\n"
                                "Example: 4 cm on map at 1 : 50 000 = 2 km on ground.\n\n"
                                "BEARINGS: measured clockwise from North, written as 3 digits (e.g., 045°).\n\n"
                                "SOLIDS:\n"
                                "• Cube: 6 faces, 12 edges, 8 vertices.\n"
                                "• Cuboid: 6 faces, 12 edges, 8 vertices.\n"
                                "• Cylinder: 2 circular faces + curved surface; 2 edges.\n"
                                "• Cone: 1 circular face + curved surface; 1 vertex.\n"
                                "• Prism: uniform cross-section; faces = 2 + number of sides of base.\n"
                                "• Pyramid: apex + polygonal base.\n\n"
                                "DRAWING (cube):\n"
                                "     ______\n"
                                "    /_____/|\n"
                                "   |     | |\n"
                                "   |_____|/"
                            ),
                            "summary": "Bisectors use equal-radius arcs; scale converts map to ground; solids are described by faces, edges and vertices.",
                            "questions": [
                                ("On a map with scale 1 : 100 000, 3 cm represents what ground distance?", "3 km"),
                                ("How many faces does a cube have?", "6"),
                            ],
                        },
                    ],
                },
            ],
        },
        # =====================================================================
        # FORM 2
        # =====================================================================
        {
            "title": "Form 2 - Algebra, Geometry and Statistics",
            "subtopics": [
                {
                    "title": "Cubes, Cube Roots, Reciprocals and Indices",
                    "notes": [
                        {
                            "title": "Cubes and Cube Roots; Reciprocals",
                            "introduction": "A cube of a number is n × n × n; a cube root reverses it. A reciprocal of a number is 1 divided by that number.",
                            "objectives": "Find cubes, cube roots and reciprocals, and use them in operations.",
                            "content": (
                                "CUBES: 1³=1, 2³=8, 3³=27, 4³=64, 5³=125, 6³=216, 10³=1000.\n"
                                "CUBE ROOTS: ∛64 = 4, ∛125 = 5.\n"
                                "ESTIMATION: ∛30 is between ∛27=3 and ∛64=4, ≈ 3.1.\n\n"
                                "RECIPROCAL of a is 1/a.\n"
                                "• Reciprocal of 4 = 1/4.\n"
                                "• Reciprocal of 3/5 = 5/3.\n"
                                "• Reciprocal of 0.5 = 2.\n"
                                "• Reciprocal of 0 is undefined.\n\n"
                                "OPERATIONS: To divide by a fraction, multiply by its reciprocal.\n"
                                "Example: 2 ÷ 1/4 = 2 × 4 = 8."
                            ),
                            "summary": "Cube root undoes cubing; reciprocal flips numerator and denominator.",
                            "questions": [
                                ("Find ∛216.", "6"),
                                ("Find the reciprocal of 2/7.", "7/2"),
                            ],
                        },
                        {
                            "title": "Indices, Standard Form and Logarithms",
                            "introduction": "Indices are powers; laws of indices simplify expressions. Logarithms are inverses of powers.",
                            "objectives": "Apply index laws, write numbers in standard form, and use logarithm laws.",
                            "content": (
                                "INDEX LAWS:\n"
                                "aᵐ × aⁿ = aᵐ⁺ⁿ\n"
                                "aᵐ ÷ aⁿ = aᵐ⁻ⁿ\n"
                                "(aᵐ)ⁿ = aᵐⁿ\n"
                                "a⁰ = 1\n"
                                "a⁻ⁿ = 1/aⁿ\n"
                                "a^(1/n) = ⁿ√a\n\n"
                                "Examples: 2³ × 2⁴ = 2⁷ = 128; (3²)³ = 3⁶ = 729; 5⁻² = 1/25.\n\n"
                                "STANDARD FORM: a × 10ⁿ, 1 ≤ a < 10.\n"
                                "Example: 45 000 = 4.5 × 10⁴; 0.0032 = 3.2 × 10⁻³.\n\n"
                                "LOGARITHMS: if a = 10ⁿ then log₁₀ a = n.\n"
                                "log 100 = 2; log 1000 = 3.\n"
                                "LAWS:\n"
                                "log(ab) = log a + log b\n"
                                "log(a/b) = log a - log b\n"
                                "log(aⁿ) = n log a\n\n"
                                "Example: log 20 + log 5 = log 100 = 2."
                            ),
                            "summary": "Add indices when multiplying, subtract when dividing; logs turn products into sums.",
                            "questions": [
                                ("Simplify 3⁴ × 3⁻².", "3² = 9"),
                                ("Write 0.00045 in standard form.", "4.5 × 10⁻⁴"),
                                ("Evaluate log 1000.", "3"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Equations, Inequalities and Motion",
                    "notes": [
                        {
                            "title": "Simultaneous Equations and Straight Lines",
                            "introduction": "Simultaneous equations are solved together to find values satisfying both. Straight-line graphs connect linear equations to geometry.",
                            "objectives": "Solve simultaneous equations by elimination/substitution and interpret gradients and intercepts.",
                            "content": (
                                "ELIMINATION:\n"
                                "Solve 2x + y = 7 and x - y = 2.\n"
                                "Add equations: 3x = 9 → x = 3.\n"
                                "Substitute x = 3 into x - y = 2 → 3 - y = 2 → y = 1.\n"
                                "Solution: (3, 1).\n\n"
                                "SUBSTITUTION: From x - y = 2 → x = y + 2; substitute into 2x + y = 7:\n"
                                "2(y + 2) + y = 7 → 3y + 4 = 7 → y = 1; x = 3.\n\n"
                                "STRAIGHT LINE: y = mx + c, m = gradient, c = y-intercept.\n"
                                "Gradient between (x₁,y₁) and (x₂,y₂) = (y₂-y₁)/(x₂-x₁).\n"
                                "Parallel lines have equal gradients."
                            ),
                            "summary": "Eliminate one variable, solve, then substitute back; y = mx + c describes a straight line.",
                            "questions": [
                                ("Solve x + y = 10 and x - y = 2.", "x = 6, y = 4"),
                                ("Find the gradient of the line joining (1,2) and (4,8).", "2"),
                            ],
                        },
                        {
                            "title": "Linear Inequalities",
                            "introduction": "Inequalities compare expressions using <, ≤, >, ≥. Solutions form a range on a number line.",
                            "objectives": "Solve linear inequalities and represent them on number lines and graphs.",
                            "content": (
                                "SYMBOLS: x > 2 means greater than 2; x ≤ 5 means at most 5.\n\n"
                                "SOLVING: same as equations but reverse the sign when multiplying/dividing by a negative.\n"
                                "Example: 3x - 4 < 11 → 3x < 15 → x < 5.\n"
                                "Example: -2x ≥ 6 → x ≤ -3 (sign reversed).\n\n"
                                "NUMBER LINE for x < 5:\n"
                                "----o====================→\n"
                                "    5   (open circle, shading left)\n\n"
                                "GRAPHICAL: two inequalities bound a region (e.g., x ≥ 0, y ≥ 0, x + y ≤ 10)."
                            ),
                            "summary": "Solve like equations; flip the sign when dividing by a negative.",
                            "questions": [
                                ("Solve 5 - 2x > 1.", "x < 2"),
                                ("Represent x ≥ -1 on a number line.", "Closed circle at -1 shaded to the right"),
                            ],
                        },
                        {
                            "title": "Linear Motion",
                            "introduction": "Linear motion studies distance, speed and time along a straight line.",
                            "objectives": "Use speed = distance/time and interpret distance-time and speed-time graphs.",
                            "content": (
                                "FORMULAS:\n"
                                "Speed = distance ÷ time\n"
                                "Distance = speed × time\n"
                                "Average speed = total distance ÷ total time\n\n"
                                "Example: 240 km in 3 h → speed = 80 km/h.\n"
                                "Average speed: 120 km in 2 h then 180 km in 2 h → total 300 km in 4 h = 75 km/h.\n\n"
                                "DISTANCE-TIME GRAPH: gradient = speed.\n"
                                "Horizontal line = at rest; straight slope = constant speed.\n\n"
                                "SPEED-TIME GRAPH: area under graph = distance; gradient = acceleration."
                            ),
                            "summary": "Speed = distance/time; average speed uses total distance and total time; graph gradients give speed or acceleration.",
                            "questions": [
                                ("A car covers 150 km in 2 h. Find its speed.", "75 km/h"),
                                ("A runner covers 100 m in 12.5 s. Find speed.", "8 m/s"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Transformations: Reflection, Rotation, Similarity",
                    "notes": [
                        {
                            "title": "Reflection and Congruence",
                            "introduction": "Reflection flips a shape across a line, producing a mirror image. Congruent figures are identical in size and shape.",
                            "objectives": "Reflect figures, identify lines of symmetry and test congruence.",
                            "content": (
                                "REFLECTION in a line: each point and its image are equidistant from the mirror line; the line is the perpendicular bisector of the segment joining them.\n"
                                "Example: reflecting (2,3) in the x-axis gives (2,-3); in the y-axis gives (-2,3).\n\n"
                                "LINES OF SYMMETRY:\n"
                                "Square: 4; rectangle: 2; equilateral triangle: 3; circle: infinite.\n\n"
                                "CONGRUENCE TESTS for triangles:\n"
                                "SSS, SAS, ASA, RHS.\n"
                                "Congruent figures have equal corresponding sides and angles."
                            ),
                            "summary": "Reflection flips across a mirror line; congruent shapes match exactly (SSS, SAS, ASA, RHS).",
                            "questions": [
                                ("Reflect (4, -1) in the x-axis.", "(4, 1)"),
                                ("How many lines of symmetry does a square have?", "4"),
                            ],
                        },
                        {
                            "title": "Rotation",
                            "introduction": "Rotation turns a shape about a fixed centre through a given angle and direction.",
                            "objectives": "Find centre, angle and direction of rotation and draw rotated images.",
                            "content": (
                                "A rotation is described by: centre, angle (e.g., 90°) and direction (clockwise/anticlockwise).\n\n"
                                "COMMON ROTATIONS about origin (0,0):\n"
                                "90° clockwise:  (x, y) → (y, -x)\n"
                                "90° anticlockwise: (x, y) → (-y, x)\n"
                                "180°:           (x, y) → (-x, -y)\n\n"
                                "Example: (3, 2) rotated 90° clockwise about origin → (2, -3).\n\n"
                                "To find the centre: join a point to its image and draw the perpendicular bisector; repeat for another point; the intersection is the centre."
                            ),
                            "summary": "Rotation uses a centre, angle and direction; 90° cw maps (x,y) to (y,-x).",
                            "questions": [
                                ("Rotate (2, 5) 90° anticlockwise about origin.", "(-5, 2)"),
                                ("Rotate (4, 1) 180° about origin.", "(-4, -1)"),
                            ],
                        },
                        {
                            "title": "Similarity and Enlargement",
                            "introduction": "Similar figures have the same shape but may differ in size. Enlargement is a transformation producing a similar figure.",
                            "objectives": "Use scale factors and apply length, area and volume ratios.",
                            "content": (
                                "Similar figures: corresponding angles equal; corresponding sides in the same ratio (scale factor k).\n\n"
                                "LENGTH RATIO: k\n"
                                "AREA RATIO: k²\n"
                                "VOLUME RATIO: k³\n\n"
                                "ENLARGEMENT: centre + scale factor k.\n"
                                "Image distance from centre = k × object distance.\n"
                                "If k > 1 enlargement; 0 < k < 1 reduction.\n\n"
                                "Example: Triangle sides 3, 4, 5 enlarged by k = 2 → sides 6, 8, 10; area ×4."
                            ),
                            "summary": "Similar shapes scale lengths by k, areas by k², volumes by k³.",
                            "questions": [
                                ("Two similar rectangles have scale factor 3. Find the area ratio.", "9 : 1"),
                                ("A square of side 4 is enlarged by factor 2. Find new area.", "64 cm² (was 16)"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Pythagoras, Trigonometry and Area",
                    "notes": [
                        {
                            "title": "Pythagoras' Theorem",
                            "introduction": "In a right-angled triangle, the square of the hypotenuse equals the sum of squares of the other two sides.",
                            "objectives": "Apply a² + b² = c² to find unknown sides and solve real problems.",
                            "content": (
                                "THEOREM: a² + b² = c², where c is the hypotenuse (opposite the right angle).\n\n"
                                "DRAWING:\n"
                                "      |\\\n"
                                "    b | \\ c\n"
                                "      |__\\\n"
                                "        a   (right angle between a and b)\n\n"
                                "Example: a = 3, b = 4 → c² = 9 + 16 = 25 → c = 5.\n"
                                "Example: c = 13, a = 5 → b² = 169 - 25 = 144 → b = 12.\n\n"
                                "APPLICATIONS: ladders against walls, diagonals of rectangles, distance between points.\n"
                                "Pythagorean triples: (3,4,5), (5,12,13), (8,15,17)."
                            ),
                            "summary": "a² + b² = c² links the sides of a right triangle; c is the hypotenuse.",
                            "questions": [
                                ("Find c if a = 6 and b = 8.", "c = 10"),
                                ("Find b if c = 17 and a = 8.", "b = 15"),
                            ],
                        },
                        {
                            "title": "Trigonometry I (SOH CAH TOA)",
                            "introduction": "Trigonometric ratios relate the sides of a right-angled triangle to its acute angles.",
                            "objectives": "Use sine, cosine and tangent to find sides and angles.",
                            "content": (
                                "RATIOS (SOH CAH TOA):\n"
                                "sin θ = opposite / hypotenuse\n"
                                "cos θ = adjacent / hypotenuse\n"
                                "tan θ = opposite / adjacent\n\n"
                                "LABELING:\n"
                                "      |\\\n"
                                " opp  | \\ hyp\n"
                                "      |__\\\n"
                                "        adj   (θ between adj and hyp)\n\n"
                                "Example: opposite = 3, hypotenuse = 5 → sin θ = 3/5 = 0.6 → θ ≈ 36.9°.\n"
                                "Example: adjacent = 4, opposite = 3 → tan θ = 3/4 = 0.75 → θ ≈ 36.9°.\n\n"
                                "Useful values: sin 30° = 0.5, cos 60° = 0.5, tan 45° = 1."
                            ),
                            "summary": "SOH CAH TOA gives ratios; use inverse sin/cos/tan to find angles.",
                            "questions": [
                                ("If opposite = 4 and adjacent = 3, find tan θ.", "4/3"),
                                ("If sin θ = 0.5, find θ.", "30°"),
                            ],
                        },
                        {
                            "title": "Area of Triangles, Quadrilaterals and Circles",
                            "introduction": "Area formulas extend to composite figures, circles and parts of circles.",
                            "objectives": "Calculate areas of triangles, quadrilaterals, circles, sectors and segments.",
                            "content": (
                                "TRIANGLE: A = ½ × base × height\n"
                                "TRIG AREA FORMULA: A = ½ ab sin C\n\n"
                                "QUADRILATERALS:\n"
                                "Parallelogram: A = base × height\n"
                                "Rhombus: A = ½ d₁ d₂\n"
                                "Trapezium: A = ½(a + b)h\n\n"
                                "REGULAR POLYGON: A = ½ × perimeter × apothem\n\n"
                                "CIRCLE: circumference C = 2πr; area A = πr² (π ≈ 22/7 or 3.142)\n"
                                "SEMICIRCLE: A = ½ πr²\n"
                                "SECTOR: A = (θ/360) × πr²; arc length = (θ/360) × 2πr\n"
                                "SEGMENT: area of sector - area of triangle formed by radii\n\n"
                                "Example: circle r = 7 cm → A = (22/7) × 49 = 154 cm²."
                            ),
                            "summary": "Use ½ab sinC for triangles, πr² for circles, θ/360 for sectors.",
                            "questions": [
                                ("Find the area of a circle radius 5 cm (π ≈ 3.14).", "78.5 cm²"),
                                ("Find the area of a sector of angle 60° in a circle of radius 6 cm (π ≈ 3.14).", "≈ 18.84 cm²"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Solids, Quadratics, Statistics, Circles and Vectors",
                    "notes": [
                        {
                            "title": "Surface Area and Volume of Solids",
                            "introduction": "Surface area measures exposed faces; volume measures space occupied.",
                            "objectives": "Compute surface areas and volumes of cubes, cuboids, cylinders, cones, spheres and pyramids.",
                            "content": (
                                "CUBE: SA = 6s²; V = s³\n"
                                "CUBOID: SA = 2(lw + lh + wh); V = lwh\n"
                                "CYLINDER: SA = 2πr² + 2πrh; V = πr²h\n"
                                "CONE: SA = πr² + πrl; V = (1/3)πr²h  (l = slant height, l² = r² + h²)\n"
                                "SPHERE: SA = 4πr²; V = (4/3)πr³\n"
                                "PYRAMID: V = (1/3) × base area × height\n"
                                "PRISM: V = cross-sectional area × length\n\n"
                                "Example: cylinder r = 7 cm, h = 10 cm → V = (22/7) × 49 × 10 = 1540 cm³."
                            ),
                            "summary": "Match each solid to its SA and V formula; cones and pyramids carry the ⅓ factor.",
                            "questions": [
                                ("Find the volume of a cylinder r = 3 cm, h = 7 cm (π ≈ 3.14).", "≈ 197.8 cm³"),
                                ("Find the surface area of a sphere radius 7 cm (π ≈ 22/7).", "616 cm²"),
                            ],
                        },
                        {
                            "title": "Quadratic Expressions and Equations",
                            "introduction": "Quadratic expressions contain x²; quadratic equations set them to zero and have up to two roots.",
                            "objectives": "Expand, factorize and solve quadratic equations, including word problems.",
                            "content": (
                                "EXPANDING: (x + 2)(x + 3) = x² + 5x + 6\n"
                                "Standard form: ax² + bx + c = 0.\n\n"
                                "FACTORIZATION: find two numbers that multiply to c and add to b.\n"
                                "x² + 5x + 6 → numbers 2 and 3 → (x + 2)(x + 3) = 0 → x = -2 or -3.\n\n"
                                "DIFFERENCE OF SQUARES: x² - 9 = (x - 3)(x + 3).\n\n"
                                "PERFECT SQUARE: (x + 3)² = x² + 6x + 9.\n\n"
                                "QUADRATIC FORMULA (later): x = (-b ± √(b² - 4ac)) / 2a.\n\n"
                                "WORD PROBLEM: The product of two consecutive numbers is 30.\n"
                                "x(x + 1) = 30 → x² + x - 30 = 0 → (x + 6)(x - 5) = 0 → x = 5 (positive) → numbers 5 and 6."
                            ),
                            "summary": "Factorize to find roots; if factorizing fails use the quadratic formula.",
                            "questions": [
                                ("Solve x² - 7x + 10 = 0.", "x = 2 or 5"),
                                ("Factorize x² - 16.", "(x - 4)(x + 4)"),
                            ],
                        },
                        {
                            "title": "Statistics: Data and Measures",
                            "introduction": "Statistics organizes numerical data and summarizes it using mean, median, mode and range.",
                            "objectives": "Build frequency tables, calculate measures of central tendency and draw bar/pie charts.",
                            "content": (
                                "MEAN = sum of values ÷ number of values\n"
                                "MEDIAN = middle value when ordered\n"
                                "MODE = most frequent value\n"
                                "RANGE = highest - lowest\n\n"
                                "Example data 4, 7, 9, 4, 6:\n"
                                "sum = 30, count = 5 → mean = 6\n"
                                "ordered 4, 4, 6, 7, 9 → median = 6\n"
                                "mode = 4; range = 9 - 4 = 5.\n\n"
                                "FREQUENCY TABLE:\n"
                                "Value | Tally | Frequency\n"
                                "  1   |  ||   | 2\n"
                                "  2   | ||||  | 4\n"
                                "  3   |  |    | 1\n"
                                "Mean from table = Σ(f × x) / Σf.\n\n"
                                "PIE CHART: angle for a category = (frequency/total) × 360°.\n"
                                "BAR CHART: bars show frequency; histogram uses touching bars for grouped data."
                            ),
                            "summary": "Mean is average, median is middle, mode is most frequent; pie chart angles = frequency/total × 360°.",
                            "questions": [
                                ("Find the mean of 2, 4, 6, 8, 10.", "6"),
                                ("Find the mode of 3, 3, 5, 7, 3.", "3"),
                                ("In a pie chart, a category is 10 out of 40. What angle does it subtend?", "90°"),
                            ],
                        },
                        {
                            "title": "Angle Properties of a Circle",
                            "introduction": "Circle theorems relate angles to chords, arcs and the centre.",
                            "objectives": "Apply circle theorems to find unknown angles.",
                            "content": (
                                "KEY THEOREMS:\n"
                                "• Angle at the centre = 2 × angle at the circumference subtended by the same arc.\n"
                                "• Angle in a semicircle = 90°.\n"
                                "• Angles in the same segment are equal.\n"
                                "• Opposite angles of a cyclic quadrilateral sum to 180°.\n"
                                "• Perpendicular from centre to a chord bisects the chord.\n"
                                "• Tangent is perpendicular to radius at point of contact.\n\n"
                                "DRAWING:\n"
                                "        ___---___\n"
                                "      /     O     \\   O = centre\n"
                                "     |      |      |\n"
                                "      \\_____|_____/\n"
                                "         chord AB\n\n"
                                "Example: If an angle at the circumference is 35°, the angle at the centre on the same arc is 70°."
                            ),
                            "summary": "Centre angle is double circumference angle; semicircle gives 90°; cyclic quadrilateral opposite angles sum to 180°.",
                            "questions": [
                                ("An angle at the circumference is 40°. Find the centre angle on the same arc.", "80°"),
                                ("One angle of a cyclic quadrilateral is 110°. Find the opposite angle.", "70°"),
                            ],
                        },
                        {
                            "title": "Vectors",
                            "introduction": "A vector has magnitude and direction; a scalar has magnitude only.",
                            "objectives": "Use vector notation, add vectors, multiply by scalars and find magnitudes.",
                            "content": (
                                "NOTATION: vector a → bold a or →AB; column vector (x, y)ᵀ.\n"
                                "MAGNITUDE: |v| = √(x² + y²).\n\n"
                                "ADDITION: add corresponding components.\n"
                                "(2, 3) + (4, -1) = (6, 2).\n\n"
                                "SCALAR MULTIPLICATION: k(x, y) = (kx, ky).\n"
                                "Example: 3(2, -1) = (6, -3).\n\n"
                                "POSITION VECTOR of point P(x, y) is OP = (x, y).\n"
                                "TRANSLATION vector moves every point by the same vector.\n\n"
                                "Example: |(3, 4)| = √(9 + 16) = 5."
                            ),
                            "summary": "Add vectors component-wise; magnitude = √(x² + y²).",
                            "questions": [
                                ("Add (1, 5) and (3, -2).", "(4, 3)"),
                                ("Find the magnitude of (6, 8).", "10"),
                            ],
                        },
                    ],
                },
            ],
        },
        # =====================================================================
        # FORM 3
        # =====================================================================
        {
            "title": "Form 3 - Advanced Algebra, Trigonometry and Probability",
            "subtopics": [
                {
                    "title": "Quadratics II, Approximation and Surds",
                    "notes": [
                        {
                            "title": "Quadratic Equations II: Completing the Square and Formula",
                            "introduction": "Not all quadratics factorize easily; completing the square and the formula always work.",
                            "objectives": "Solve quadratics by completing the square and formula; analyze nature of roots.",
                            "content": (
                                "QUADRATIC FORMULA: x = (-b ± √(b² - 4ac)) / 2a\n\n"
                                "Example: x² + 4x + 3 = 0 → a=1, b=4, c=3.\n"
                                "x = (-4 ± √(16 - 12)) / 2 = (-4 ± 2)/2 → x = -1 or -3.\n\n"
                                "COMPLETING THE SQUARE: x² + 6x + 2 = 0\n"
                                "→ (x + 3)² - 9 + 2 = 0 → (x + 3)² = 7 → x = -3 ± √7.\n\n"
                                "DISCRIMINANT D = b² - 4ac:\n"
                                "D > 0 → two distinct real roots\n"
                                "D = 0 → one repeated root\n"
                                "D < 0 → no real roots\n\n"
                                "GRAPH: y = ax² + bx + c is a parabola; opens upward if a > 0, downward if a < 0."
                            ),
                            "summary": "Formula x = (-b ± √(b²-4ac))/2a; discriminant tells the nature of roots.",
                            "questions": [
                                ("Use the formula to solve x² - 5x + 6 = 0.", "x = 2 or 3"),
                                ("Find the discriminant of x² + 2x + 5 = 0.", "-16 (no real roots)"),
                            ],
                        },
                        {
                            "title": "Approximation and Errors",
                            "introduction": "Approximations round values; errors measure the difference between exact and approximated values.",
                            "objectives": "Round to significant figures and decimal places; compute absolute and percentage errors and bounds.",
                            "content": (
                                "SIGNIFICANT FIGURES: count from the first non-zero digit.\n"
                                "45 372 to 3 s.f. = 45 400; 0.004576 to 2 s.f. = 0.0046.\n\n"
                                "DECIMAL PLACES: 3.14159 to 2 d.p. = 3.14.\n\n"
                                "ABSOLUTE ERROR = |approximation - exact value|\n"
                                "PERCENTAGE ERROR = (absolute error / exact value) × 100%\n\n"
                                "Example: exact 4.8, approx 5 → error 0.2 → % error = (0.2/4.8)×100% ≈ 4.17%.\n\n"
                                "UPPER AND LOWER BOUNDS: if a number is 5.6 to 1 d.p.,\n"
                                "lower bound = 5.55, upper bound = 5.65.\n\n"
                                "Absolute error of a rounded number = ½ × place value unit."
                            ),
                            "summary": "Abs error = |approx - exact|; % error = abs error / exact × 100; bounds use ±½ unit.",
                            "questions": [
                                ("Round 0.006789 to 2 significant figures.", "0.0068"),
                                ("A number is 12 to the nearest whole. What are its lower and upper bounds?", "11.5 and 12.5"),
                            ],
                        },
                        {
                            "title": "Surds",
                            "introduction": "A surd is an irrational root, like √2. Surds are simplified using root laws.",
                            "objectives": "Simplify surds, perform operations and rationalize denominators.",
                            "content": (
                                "RULES: √(ab) = √a × √b; √(a/b) = √a / √b.\n\n"
                                "SIMPLIFY: √12 = √(4×3) = 2√3; √50 = 5√2.\n\n"
                                "ADD/SUBTRACT: like surds only. 3√2 + 5√2 = 8√2; √2 + √3 cannot combine.\n\n"
                                "MULTIPLY: 2√3 × 3√2 = 6√6; √2 × √2 = 2.\n\n"
                                "DIVIDE/RATIONALIZE: multiply top and bottom by the surd.\n"
                                "1/√2 = (1×√2)/(√2×√2) = √2/2.\n"
                                "1/(3 - √2) = (3 + √2)/((3-√2)(3+√2)) = (3 + √2)/(9 - 2) = (3 + √2)/7."
                            ),
                            "summary": "Simplify roots by extracting perfect squares; rationalize by multiplying by the conjugate.",
                            "questions": [
                                ("Simplify √72.", "6√2"),
                                ("Rationalize 2/√5.", "2√5/5"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Trigonometry II, Logarithms and Commercial Arithmetic II",
                    "notes": [
                        {
                            "title": "Trigonometry II: Identities, Sine and Cosine Rules",
                            "introduction": "Trigonometric identities connect ratios; sine and cosine rules solve non-right triangles.",
                            "objectives": "Use identities, sine rule and cosine rule to solve triangles.",
                            "content": (
                                "IDENTITIES:\n"
                                "sin²θ + cos²θ = 1\n"
                                "tan θ = sin θ / cos θ\n\n"
                                "SINE RULE: a/sin A = b/sin B = c/sin C\n"
                                "COSINE RULE: a² = b² + c² - 2bc cos A\n"
                                "AREA: A = ½ ab sin C\n\n"
                                "Example (sine rule): A = 30°, a = 5, B = 45°.\n"
                                "b = a sinB / sinA = 5 × sin45° / sin30° = 5 × 0.7071 / 0.5 ≈ 7.07.\n\n"
                                "Example (cosine rule): b = 4, c = 6, A = 60°.\n"
                                "a² = 16 + 36 - 2(4)(6)cos60° = 52 - 48(0.5) = 28 → a ≈ 5.29."
                            ),
                            "summary": "Sine rule for angle-side pairs; cosine rule for SAS/SSS; area = ½ab sinC.",
                            "questions": [
                                ("Use sine rule: A = 40°, a = 8, B = 60°. Find b.", "b ≈ 10.78"),
                                ("Use cosine rule: b = 3, c = 5, A = 90°. Find a.", "a ≈ 5.83"),
                            ],
                        },
                        {
                            "title": "Further Logarithms",
                            "introduction": "Logarithms solve exponential equations; further logs include change of base and log equations.",
                            "objectives": "Apply log laws, change base and solve simple logarithmic equations.",
                            "content": (
                                "LAWS: log(ab) = log a + log b; log(a/b) = log a - log b; log(aⁿ) = n log a.\n\n"
                                "CHANGE OF BASE: log_b a = log a / log b (any common base).\n\n"
                                "SOLVE: log₂ x = 3 → x = 2³ = 8.\n"
                                "Solve log x + log 4 = 2 → log(4x) = 2 → 4x = 100 → x = 25.\n\n"
                                "Solve 2ˣ = 16 → x = log 16 / log 2 = 4."
                            ),
                            "summary": "Use log laws to combine/split logs; change of base converts to a common base.",
                            "questions": [
                                ("Solve log₃ x = 2.", "x = 9"),
                                ("Simplify log 8 + log 125.", "log 1000 = 3"),
                            ],
                        },
                        {
                            "title": "Commercial Arithmetic II",
                            "introduction": "Advanced commercial topics include compound interest, depreciation, hire purchase and appreciation.",
                            "objectives": "Calculate compound interest, depreciation, hire purchase and exchange rates.",
                            "content": (
                                "COMPOUND INTEREST: A = P(1 + r/100)ⁿ\n"
                                "Example: P = 10 000, r = 10%, n = 2 → A = 10 000(1.1)² = 12 100 → interest = 2 100.\n\n"
                                "DEPRECIATION: A = P(1 - r/100)ⁿ\n"
                                "Example: car 200 000 at 20% p.a. for 2 years → A = 200 000(0.8)² = 128 000.\n\n"
                                "HIRE PURCHASE: deposit + (balance ÷ number of instalments).\n"
                                "Example: price 60 000, deposit 20 000, 8 instalments → each = 5 000.\n\n"
                                "APPRECIATION: increase in value; same as compound interest with positive rate.\n\n"
                                "EXCHANGE RATES: convert using the given rate, e.g., $1 = KSh 130."
                            ),
                            "summary": "Compound interest/appreciation grow as P(1+r/100)ⁿ; depreciation shrinks as P(1-r/100)ⁿ.",
                            "questions": [
                                ("Find compound interest on KSh 5 000 at 10% for 2 years.", "KSh 1 050"),
                                ("A machine worth KSh 80 000 depreciates 25% per year. Value after 2 years?", "KSh 45 000"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Circle Geometry, Matrices, Variation and Sequences",
                    "notes": [
                        {
                            "title": "Circle Chords and Tangents",
                            "introduction": "Chords and tangents have key geometric properties used to solve circle problems.",
                            "objectives": "Apply chord and tangent theorems.",
                            "content": (
                                "• Perpendicular from centre to a chord bisects the chord.\n"
                                "• Equal chords subtend equal angles at the centre.\n"
                                "• Tangent is perpendicular to radius at point of contact.\n"
                                "• Tangents from an external point are equal in length.\n"
                                "• Angle between tangent and chord equals angle in the alternate segment.\n\n"
                                "Example: chord AB length 8 cm, perpendicular distance from centre 3 cm → radius = √(4² + 3²) = 5 cm."
                            ),
                            "summary": "Chord bisectors pass through the centre; tangents are perpendicular to radii.",
                            "questions": [
                                ("A chord of length 10 cm is 12 cm from the centre. Find the radius.", "13 cm"),
                                ("Two tangents from external point P are 7 cm each. What is the property?", "Tangents from an external point are equal."),
                            ],
                        },
                        {
                            "title": "Matrices",
                            "introduction": "A matrix is a rectangular array of numbers; operations follow specific rules.",
                            "objectives": "Add, subtract, multiply matrices and find determinants and inverses.",
                            "content": (
                                "NOTATION: A = [[a, b], [c, d]] (2×2 matrix).\n\n"
                                "ADD/SUBTRACT: element-wise (same size required).\n\n"
                                "MULTIPLY: row × column.\n"
                                "Example: [[1,2],[3,4]] × [[5],[6]] = [[1×5 + 2×6],[3×5 + 4×6]] = [[17],[39]].\n\n"
                                "DETERMINANT of [[a,b],[c,d]] = ad - bc.\n"
                                "Example: [[2,3],[1,4]] → det = 8 - 3 = 5.\n\n"
                                "INVERSE of [[a,b],[c,d]] = (1/det) × [[d, -b], [-c, a]].\n"
                                "Only square matrices with det ≠ 0 have inverses.\n\n"
                                "IDENTITY: I = [[1,0],[0,1]]; A × I = A."
                            ),
                            "summary": "Multiply rows by columns; det = ad-bc; inverse = (1/det) × adjugate.",
                            "questions": [
                                ("Find the determinant of [[3,2],[4,5]].", "7"),
                                ("Multiply [[1,0],[0,1]] × [[7],[9]].", "[[7],[9]]"),
                            ],
                        },
                        {
                            "title": "Formulae and Variation",
                            "introduction": "Changing the subject of a formula rearranges it. Variation describes how quantities relate.",
                            "objectives": "Rearrange formulae and solve direct, inverse, joint and partial variation problems.",
                            "content": (
                                "CHANGING SUBJECT: make x the subject of y = (x + 3)/2.\n"
                                "2y = x + 3 → x = 2y - 3.\n\n"
                                "DIRECT: y ∝ x → y = kx.\n"
                                "INVERSE: y ∝ 1/x → y = k/x.\n"
                                "JOINT: y ∝ xz → y = kxz.\n"
                                "PARTIAL: y = k₁x + k₂z (partly direct, partly other).\n\n"
                                "Example: y varies directly as x; y = 12 when x = 4 → k = 3 → y = 3x.\n"
                                "Example: y varies inversely as x; y = 6 when x = 2 → k = 12 → y = 12/x."
                            ),
                            "summary": "Find k from given values, then write the variation equation.",
                            "questions": [
                                ("y varies directly as x; y = 15 when x = 5. Find y when x = 8.", "24"),
                                ("Make x the subject of y = 3x - 5.", "x = (y + 5)/3"),
                            ],
                        },
                        {
                            "title": "Sequences and Series",
                            "introduction": "A sequence is an ordered list of numbers; a series is their sum. Arithmetic and geometric sequences follow patterns.",
                            "objectives": "Find nth terms and sums of arithmetic and geometric series.",
                            "content": (
                                "ARITHMETIC SEQUENCE: common difference d.\n"
                                "nth term: aₙ = a + (n-1)d\n"
                                "Sum: Sₙ = n/2 [2a + (n-1)d]\n"
                                "Example: 2, 5, 8, 11, ... a=2, d=3 → 10th term = 2 + 9(3) = 29.\n"
                                "Sum of first 10 terms = 10/2 [4 + 9×3] = 5[31] = 155.\n\n"
                                "GEOMETRIC SEQUENCE: common ratio r.\n"
                                "nth term: aₙ = a rⁿ⁻¹\n"
                                "Sum: Sₙ = a(rⁿ - 1)/(r - 1) for r ≠ 1.\n"
                                "Example: 3, 6, 12, ... a=3, r=2 → 5th term = 3×2⁴ = 48."
                            ),
                            "summary": "Arithmetic adds d; geometric multiplies by r; both have nth-term and sum formulas.",
                            "questions": [
                                ("Find the 10th term of 4, 7, 10, ...", "31"),
                                ("Find the sum of the first 5 terms of 1, 2, 4, 8, ...", "31"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Vectors II, Binomial Expansion, Probability and Rates of Work",
                    "notes": [
                        {
                            "title": "Vectors II",
                            "introduction": "Vector geometry uses position vectors and ratios to prove properties of figures.",
                            "objectives": "Use position vectors, ratios and vector geometry.",
                            "content": (
                                "POSITION VECTOR: OP = (x, y) for P(x, y).\n"
                                "Vector AB = OB - OA.\n\n"
                                "RATIO: if P divides AB in ratio m:n, then OP = (n OA + m OB)/(m + n).\n\n"
                                "Example: A(1,2), B(7,8); P divides AB in 1:2.\n"
                                "P = (2·A + 1·B)/3 = ((2+7)/3, (4+8)/3) = (3, 4).\n\n"
                                "GEOMETRIC USES: prove points are collinear (vectors are parallel), find midpoints (ratio 1:1)."
                            ),
                            "summary": "AB = OB - OA; ratio division uses weighted average of position vectors.",
                            "questions": [
                                ("A(2,1), B(8,7). Find vector AB.", "(6, 6)"),
                                ("Find midpoint of (2,4) and (6,8).", "(4, 6)"),
                            ],
                        },
                        {
                            "title": "Binomial Expansion",
                            "introduction": "The binomial theorem expands (a + b)ⁿ using coefficients from Pascal's triangle.",
                            "objectives": "Expand binomials and find specific terms.",
                            "content": (
                                "PASCAL'S TRIANGLE:\n"
                                "       1\n"
                                "      1 1\n"
                                "     1 2 1\n"
                                "    1 3 3 1\n"
                                "   1 4 6 4 1\n\n"
                                "(a + b)ⁿ = Σ C(n,k) aⁿ⁻ᵏ bᵏ, where C(n,k) = n! / [k!(n-k)!].\n\n"
                                "Example: (x + 2)³ = x³ + 3x²(2) + 3x(2²) + 2³ = x³ + 6x² + 12x + 8.\n\n"
                                "FINDING A TERM: (1 + x)⁵; the 3rd term = C(5,2) · 1³ · x² = 10x²."
                            ),
                            "summary": "Use Pascal's triangle or nCr for coefficients; expand term by term.",
                            "questions": [
                                ("Expand (x + 1)⁴.", "x⁴ + 4x³ + 6x² + 4x + 1"),
                                ("Find the coefficient of x² in (1 + x)⁵.", "10"),
                            ],
                        },
                        {
                            "title": "Probability",
                            "introduction": "Probability measures likelihood; it ranges from 0 (impossible) to 1 (certain).",
                            "objectives": "Calculate probabilities, use sample spaces, tree diagrams and rules for mutually exclusive and independent events.",
                            "content": (
                                "FORMULA: P(E) = favourable outcomes / total outcomes.\n"
                                "Example: P(even on a die) = 3/6 = 1/2.\n\n"
                                "MUTUALLY EXCLUSIVE: P(A or B) = P(A) + P(B).\n"
                                "Example: P(1 or 2 on a die) = 1/6 + 1/6 = 1/3.\n\n"
                                "INDEPENDENT: P(A and B) = P(A) × P(B).\n"
                                "Example: P(head and a 6) = ½ × 1/6 = 1/12.\n\n"
                                "TREE DIAGRAM: branches show outcomes with probabilities; multiply along branches, add across.\n\n"
                                "COMPLEMENT: P(not E) = 1 - P(E)."
                            ),
                            "summary": "OR adds for mutually exclusive; AND multiplies for independent events; complement = 1 - P.",
                            "questions": [
                                ("P(rolling a 6 on a die)?", "1/6"),
                                ("Two coins tossed. Find P(two heads).", "1/4"),
                                ("P(not rolling a 4)?", "5/6"),
                            ],
                        },
                        {
                            "title": "Compound Proportions and Rates of Work",
                            "introduction": "Compound proportion combines direct and inverse proportions; rates of work compare how fast tasks are done.",
                            "objectives": "Solve compound proportion and combined work problems.",
                            "content": (
                                "DIRECT & INVERSE combined: more workers do more work (direct), but more workers take less time (inverse).\n\n"
                                "Example: 6 workers build a wall in 10 days. How long for 15 workers?\n"
                                "Workers × days = constant → 6 × 10 = 15 × d → d = 4 days.\n\n"
                                "RATES OF WORK: If A completes a job in 6 h (rate 1/6) and B in 3 h (rate 1/3):\n"
                                "combined rate = 1/6 + 1/3 = 3/6 = 1/2 → time = 2 h.\n\n"
                                "General: combined time = 1 / (1/t₁ + 1/t₂)."
                            ),
                            "summary": "Inverse proportion: workers × days = constant; add rates for combined work.",
                            "questions": [
                                ("4 taps fill a tank in 9 h. How long for 6 taps?", "6 h"),
                                ("A does a job in 12 h, B in 6 h. Time together?", "4 h"),
                            ],
                        },
                    ],
                },
            ],
        },
        # =====================================================================
        # FORM 4
        # =====================================================================
        {
            "title": "Form 4 - Transformations, Loci, Trigonometry III, Calculus and Statistics",
            "subtopics": [
                {
                    "title": "Matrices and Transformations; Statistics II",
                    "notes": [
                        {
                            "title": "Matrices and Transformations",
                            "introduction": "Matrices can represent geometric transformations of the plane.",
                            "objectives": "Use matrices for reflection, rotation, enlargement and translation, and combine transformations.",
                            "content": (
                                "TRANSFORMATION MATRICES (about origin):\n"
                                "Reflection in x-axis: [[1,0],[0,-1]]\n"
                                "Reflection in y-axis: [[-1,0],[0,1]]\n"
                                "Rotation 90° anticlockwise: [[0,-1],[1,0]]\n"
                                "Rotation 180°: [[-1,0],[0,-1]]\n"
                                "Enlargement factor k: [[k,0],[0,k]]\n\n"
                                "Example: rotate (2, 3) 90° anticlockwise: [[0,-1],[1,0]] × [[2],[3]] = [[-3],[2]].\n\n"
                                "TRANSLATION: add a vector, not a matrix multiplication.\n\n"
                                "COMBINED: apply matrices in order; the product represents the combined transformation."
                            ),
                            "summary": "Each transformation has a 2×2 matrix; multiply matrix by position vector.",
                            "questions": [
                                ("Reflect (5, 2) in the y-axis using a matrix.", "(-5, 2)"),
                                ("Enlarge (3, 4) by factor 2.", "(6, 8)"),
                            ],
                        },
                        {
                            "title": "Statistics II: Grouped Data",
                            "introduction": "Grouped data is organized into class intervals; measures use midpoints and cumulative frequencies.",
                            "objectives": "Compute mean, median, mode, quartiles and draw histograms and ogives for grouped data.",
                            "content": (
                                "CLASS TABLE:\n"
                                "Class    | Frequency f | Midpoint x | f·x\n"
                                "10 - 19  |     3       |   14.5     | 43.5\n"
                                "20 - 29  |     7       |   24.5     | 171.5\n"
                                "30 - 39  |     5       |   34.5     | 172.5\n"
                                "Total    |    15       |            | 387.5\n\n"
                                "MEAN = Σfx / Σf = 387.5 / 15 ≈ 25.83.\n\n"
                                "MEDIAN CLASS: position = (N+1)/2 = 8th value → in class 20-29.\n"
                                "MEDIAN = L + [(N/2 - cf)/f] × c\n"
                                "L = lower class boundary, cf = cumulative frequency before, c = class width.\n\n"
                                "QUARTILES: Q₁ at N/4, Q₂ (median) at N/2, Q₃ at 3N/4.\n\n"
                                "HISTOGRAM: bars touch; frequency = area.\n"
                                "OGIVE: cumulative frequency curve; median read at N/2."
                            ),
                            "summary": "Use midpoints for grouped mean; median class from cumulative frequency; ogive reads median.",
                            "questions": [
                                ("In grouped data, what is the midpoint of class 40-49?", "44.5"),
                                ("For N = 40, at what cumulative frequency is the median found?", "20"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Loci and Trigonometry III",
                    "notes": [
                        {
                            "title": "Loci",
                            "introduction": "A locus is the set of all points satisfying a given condition.",
                            "objectives": "Describe and construct common loci and their intersections.",
                            "content": (
                                "COMMON LOCI:\n"
                                "• Points at fixed distance r from a point P → circle of radius r centred at P.\n"
                                "• Points equidistant from two points A and B → perpendicular bisector of AB.\n"
                                "• Points equidistant from two intersecting lines → angle bisectors.\n"
                                "• Points at fixed distance d from a line → two parallel lines, distance d on each side.\n\n"
                                "INTERSECTION OF LOCI: the point(s) satisfying both conditions simultaneously.\n\n"
                                "Example: locus equidistant from A and B, and 3 cm from A → intersection points of perpendicular bisector and circle."
                            ),
                            "summary": "Circle, perpendicular bisector, angle bisector and parallel lines are the standard loci.",
                            "questions": [
                                ("What is the locus of points equidistant from two points A and B?", "The perpendicular bisector of AB."),
                                ("Locus of points 4 cm from a fixed point P?", "A circle of radius 4 cm centred at P."),
                            ],
                        },
                        {
                            "title": "Trigonometry III: Bearings, Elevation and Depression",
                            "introduction": "Bearings give direction; angles of elevation and depression measure vertical inclination.",
                            "objectives": "Solve bearing problems and calculate elevation/depression angles.",
                            "content": (
                                "BEARINGS: measured clockwise from North, written with 3 digits.\n"
                                "Example: North-East = 045°; South = 180°; South-West = 225°.\n"
                                "Back bearing = forward bearing ± 180°.\n\n"
                                "ANGLE OF ELEVATION: angle above horizontal when looking up.\n"
                                "ANGLE OF DEPRESSION: angle below horizontal when looking down.\n\n"
                                "DRAWING:\n"
                                "  observer →→→ horizontal\n"
                                "        \\ elevation θ  (looking up to top of tower)\n"
                                "         \\\n"
                                "          tower\n\n"
                                "Example: observer 20 m from a tower sees the top at 30° elevation.\n"
                                "height = 20 × tan 30° ≈ 11.55 m.\n\n"
                                "3-D TRIGONOMETRY: use right triangles in space; combine sine/cosine rules."
                            ),
                            "summary": "Bearings measured clockwise from North; tan θ = opposite/adjacent gives heights.",
                            "questions": [
                                ("Write the bearing of South-East as three digits.", "135°"),
                                ("Observer 10 m from a pole sees top at 45°. Find pole height.", "10 m"),
                            ],
                        },
                    ],
                },
                {
                    "title": "3D Geometry, Longitudes/Latitudes and Linear Programming",
                    "notes": [
                        {
                            "title": "Three-Dimensional Geometry",
                            "introduction": "3D coordinates extend to (x, y, z); distances and angles are found using Pythagoras in space.",
                            "objectives": "Find distances and angles in 3D shapes.",
                            "content": (
                                "DISTANCE between points (x₁,y₁,z₁) and (x₂,y₂,z₂):\n"
                                "d = √[(x₂-x₁)² + (y₂-y₁)² + (z₂-z₁)²].\n\n"
                                "Example: distance between (0,0,0) and (2,3,6):\n"
                                "d = √(4 + 9 + 36) = √49 = 7.\n\n"
                                "SPACE DIAGONAL of cuboid l×w×h: √(l² + w² + h²).\n\n"
                                "ANGLES: use right triangles formed by diagonals and edges; apply trig ratios.\n"
                                "Example: cuboid 3×4×5 → space diagonal = √(9+16+25) = √50 ≈ 7.07."
                            ),
                            "summary": "Distance in 3D uses three squared differences; space diagonal = √(l²+w²+h²).",
                            "questions": [
                                ("Find distance between (1,2,2) and (4,6,14).", "13"),
                                ("Space diagonal of a cube of side 3 cm?", "3√3 ≈ 5.20 cm"),
                            ],
                        },
                        {
                            "title": "Longitudes and Latitudes",
                            "introduction": "Latitude and longitude define positions on Earth; they also give distances and time differences.",
                            "objectives": "Calculate distances along meridians and the equator, and time differences.",
                            "content": (
                                "LATITUDE: angle north or south of the equator (0°).\n"
                                "LONGITUDE: angle east or west of the Prime Meridian (0°).\n\n"
                                "DISTANCE ALONG A MERIDIAN (1° latitude ≈ 111 km):\n"
                                "Distance = latitude difference × 111 km (or × 60 nautical miles).\n"
                                "Example: from 0° to 10°N = 10 × 111 = 1110 km.\n\n"
                                "DISTANCE ALONG EQUATOR:\n"
                                "1° longitude = 111 km. Distance = longitude difference × 111 km.\n"
                                "Example: 0° to 30°E along equator = 30 × 111 = 3330 km.\n\n"
                                "DISTANCE ALONG A PARALLEL (latitude θ):\n"
                                "Distance = longitude difference × 111 × cos θ.\n\n"
                                "TIME: 15° longitude = 1 hour. East is ahead in time.\n"
                                "Example: 30°E is 2 hours ahead of 0°."
                            ),
                            "summary": "1° latitude or equator longitude ≈ 111 km; parallel distance multiplies by cos(latitude); 15° = 1 hour.",
                            "questions": [
                                ("Distance along meridian from 5°N to 15°N.", "1110 km"),
                                ("Time difference between 0° and 45°E.", "3 hours"),
                            ],
                        },
                        {
                            "title": "Linear Programming",
                            "introduction": "Linear programming finds the best (maximum/minimum) value of an objective function subject to constraints.",
                            "objectives": "Form inequalities, graph feasible regions and optimize objective functions.",
                            "content": (
                                "STEPS:\n"
                                "1. Define variables (e.g., x = number of items A, y = items B).\n"
                                "2. Write inequalities (constraints) from the problem.\n"
                                "3. Include x ≥ 0, y ≥ 0.\n"
                                "4. Graph each inequality; shade the feasible region.\n"
                                "5. Objective function: P = ax + by.\n"
                                "6. Test corner points; choose maximum or minimum.\n\n"
                                "Example: maximize P = 3x + 2y subject to x + y ≤ 4, x ≥ 0, y ≥ 0.\n"
                                "Corner points: (0,0) → 0; (4,0) → 12; (0,4) → 8; (2,2) → 10. Maximum = 12 at (4,0)."
                            ),
                            "summary": "Graph constraints to find the feasible region, then test corner points in the objective function.",
                            "questions": [
                                ("Why do we test corner points in linear programming?", "The optimum occurs at a vertex of the feasible region."),
                                ("Maximize P = x + 2y with x + y ≤ 6, x,y ≥ 0.", "12 at (0,6)"),
                            ],
                        },
                    ],
                },
                {
                    "title": "Differentiation, Area Approximation and Integration",
                    "notes": [
                        {
                            "title": "Differentiation",
                            "introduction": "Differentiation measures the rate of change of a function and the gradient of a curve.",
                            "objectives": "Differentiate polynomials, find gradients, stationary points and applications.",
                            "content": (
                                "POWER RULE: if y = xⁿ, dy/dx = nxⁿ⁻¹.\n"
                                "Example: y = 3x² → dy/dx = 6x.\n"
                                "Example: y = 5x³ + 2x → dy/dx = 15x² + 2.\n\n"
                                "GRADIENT AT A POINT: substitute x.\n"
                                "y = x² at x = 2 → dy/dx = 2x = 4.\n\n"
                                "STATIONARY POINTS: dy/dx = 0.\n"
                                "y = x² - 4x → dy/dx = 2x - 4 = 0 → x = 2; y = -4. Minimum point (2, -4).\n\n"
                                "SECOND DERIVATIVE d²y/dx²:\n"
                                "> 0 → minimum; < 0 → maximum.\n\n"
                                "APPLICATIONS: velocity = ds/dt; acceleration = dv/dt."
                            ),
                            "summary": "Power rule nxⁿ⁻¹; stationary points where dy/dx = 0; second derivative classifies them.",
                            "questions": [
                                ("Differentiate y = 5x³.", "dy/dx = 15x²"),
                                ("Find derivative of y = 4x + 7.", "dy/dx = 4"),
                                ("Find the stationary point of y = x² - 6x.", "x = 3, y = -9 (minimum)"),
                            ],
                        },
                        {
                            "title": "Area Approximation",
                            "introduction": "Areas under curves can be approximated using strips; the trapezium rule is a standard method.",
                            "objectives": "Estimate areas using the trapezium rule and understand approximation error.",
                            "content": (
                                "TRAPEZIUM RULE:\n"
                                "Area ≈ ½h [y₀ + 2(y₁ + y₂ + ... + yₙ₋₁) + yₙ]\n"
                                "where h = strip width.\n\n"
                                "Example: approximate area under y = x² from x = 0 to x = 2 using h = 1:\n"
                                "x:    0   1   2\n"
                                "y:    0   1   4\n"
                                "Area ≈ ½(1)[0 + 2(1) + 4] = ½ × 6 = 3 square units.\n\n"
                                "Error: approximation is generally an over- or under-estimate depending on the curve; smaller h gives better accuracy."
                            ),
                            "summary": "Trapezium rule sums trapezoids; smaller strips improve accuracy.",
                            "questions": [
                                ("State the trapezium rule formula.", "Area ≈ ½h[y₀ + 2(sum of interior y) + yₙ]"),
                                ("If h = 0.5, how many strips cover x = 0 to 2?", "4 strips"),
                            ],
                        },
                        {
                            "title": "Integration",
                            "introduction": "Integration is the reverse of differentiation and is used to find areas under curves.",
                            "objectives": "Find indefinite and definite integrals and calculate areas.",
                            "content": (
                                "RULE: ∫xⁿ dx = xⁿ⁺¹/(n+1) + c  (n ≠ -1).\n"
                                "Example: ∫3x² dx = x³ + c.\n\n"
                                "DEFINITE INTEGRAL: ∫[a to b] f(x) dx = F(b) - F(a).\n"
                                "Example: ∫[0 to 2] x² dx = [x³/3]₀² = 8/3 - 0 = 8/3 ≈ 2.67.\n\n"
                                "AREA UNDER A CURVE: area = ∫[a to b] y dx.\n"
                                "Area below the x-axis is negative; take absolute value for area.\n\n"
                                "CONSTANT: ∫k dx = kx + c."
                            ),
                            "summary": "Integrate by raising the power and dividing; definite integral gives area via F(b)-F(a).",
                            "questions": [
                                ("Evaluate ∫ 4x³ dx.", "x⁴ + c"),
                                ("Find area under y = x from x = 0 to x = 3.", "4.5 square units"),
                            ],
                        },
                    ],
                },
            ],
        },
    ],
}