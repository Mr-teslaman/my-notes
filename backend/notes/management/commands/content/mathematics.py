# backend/notes/management/commands/content/mathematics.py
# Complete Kenyan Secondary Mathematics curriculum (Forms 1-4)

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
                            "Place Value, Reading and Rounding",
                            "Natural numbers are counting numbers 1, 2, 3, ... Each digit has a place value and total value.",
                            "Identify place and total value, read large numbers, round off, classify odd/even and prime/composite.",
                            "PLACE VALUE (4 738 215): Millions=4, Hundred-thousands=7, Ten-thousands=3, Thousands=8, Hundreds=2, Tens=1, Ones=5.\n"
                            "Total value = digit × place value (7 → 700 000).\n"
                            "READING: 'four million, seven hundred thirty-eight thousand, two hundred fifteen'.\n"
                            "ROUNDING: check the digit to the right; ≥5 round up.\n"
                            "4 738 215 to nearest 1000 = 4 738 000.\n"
                            "ODD: end 1,3,5,7,9. EVEN: end 0,2,4,6,8. PRIME: exactly two factors (2,3,5,7,11...). COMPOSITE: more than two factors. 1 is neither.\n"
                            "BASIC OPERATIONS: +, −, ×, ÷ follow BODMAS.",
                            "Place value gives a digit's worth; rounding depends on the next digit; primes have exactly two factors.",
                            [("Total value of 6 in 5 604 321?", "6 000 000"),
                             ("Round 48 372 to nearest hundred.", "48 400"),
                             ("Is 91 prime or composite?", "Composite (7×13)")],
                        ),
                        _n(
                            "Word Problems on Natural Numbers",
                            "Word problems apply the four operations to real-life situations.",
                            "Translate word problems into arithmetic expressions and solve them.",
                            "Steps: read carefully, identify operation(s), set up, compute, check.\n"
                            "Example: A school has 1 250 pupils; 845 are girls. Boys = 1250 - 845 = 405.\n"
                            "Example: 24 cartons hold 12 bottles each. Total bottles = 24 × 12 = 288.",
                            "Identify the operation, set up, compute, verify.",
                            [("A trader sells 35 books at KSh 250 each. Total?", "KSh 8 750"),
                             ("A tank has 960 L; 380 L used. Remaining?", "580 L")],
                        ),
                    ],
                },
                {
                    "title": "Factors",
                    "notes": [
                        _n(
                            "Factors, Prime Factors and Factor Trees",
                            "A factor divides a number exactly. Prime factors are factors that are themselves prime.",
                            "Find factors, express numbers in prime factor form using factor trees and index form.",
                            "Factors of 12: 1,2,3,4,6,12.\n"
                            "Factor tree for 36: 36 → 4,9 → 2,2,3,3.\n"
                            "Prime factorization 36 = 2² × 3².\n"
                            "POWER FORM: a×a×a = a³. 2×2×2×5 = 2³×5.\n"
                            "60 = 2² × 3 × 5.",
                            "Factor trees break numbers to prime factors written as powers.",
                            [("72 as prime factors?", "2³ × 3²"),
                             ("List factors of 18.", "1,2,3,6,9,18")],
                        ),
                    ],
                },
                {
                    "title": "Divisibility Tests",
                    "notes": [
                        _n(
                            "Divisibility Rules 2–11",
                            "Divisibility tests check whether a number divides without long division.",
                            "Apply rules for 2,3,4,5,6,8,9,10,11.",
                            "2: last digit even. 3: digit sum divisible by 3. 4: last two digits divisible by 4. 5: last digit 0 or 5. 6: divisible by 2 and 3. 8: last three digits divisible by 8. 9: digit sum divisible by 9. 10: last digit 0. 11: alternating digit sum difference 0 or multiple of 11.\n"
                            "Example: 3 564 divisible by 4? 64 ÷ 4 = 16 → yes.\n"
                            "Example: 4 587 by 3? 4+5+8+7 = 24 → yes.",
                            "Quick digit tests; check 2 and 3 for 6.",
                            [("Is 7 812 divisible by 9?", "Yes (sum 18)"),
                             ("Is 1 320 divisible by 8?", "Yes (320÷8=40)")],
                        ),
                    ],
                },
                {
                    "title": "Greatest Common Divisor (GCD/HCF)",
                    "notes": [
                        _n(
                            "HCF by Listing and Prime Factors",
                            "HCF is the largest number that divides two or more numbers.",
                            "Find HCF by listing factors and by prime factorization; solve word problems.",
                            "Listing for 12 & 18: common factors 1,2,3,6 → HCF = 6.\n"
                            "Prime method: 12 = 2²×3, 18 = 2×3² → HCF = 2×3 = 6 (common primes, lowest powers).\n"
                            "Example: HCF of 24 & 36: 24 = 2³×3, 36 = 2²×3² → HCF = 2²×3 = 12.",
                            "HCF uses common primes with lowest powers.",
                            [("HCF of 20 and 30?", "10"),
                             ("HCF of 16, 24, 40?", "8")],
                        ),
                    ],
                },
                {
                    "title": "Least Common Multiple (LCM)",
                    "notes": [
                        _n(
                            "LCM and Applications",
                            "LCM is the smallest number divisible by two or more numbers.",
                            "Find LCM and solve real-life cycle problems.",
                            "12 & 18: multiples of 12: 12,24,36...; of 18: 18,36... → LCM = 36.\n"
                            "Prime method: 12=2²×3, 18=2×3² → LCM = 2²×3² = 36 (all primes, highest power).\n"
                            "Word problem: two bells ring every 12 and 18 min; next together after 36 min.",
                            "LCM uses all primes with highest powers.",
                            [("LCM of 8 and 12?", "24"),
                             ("Two taps fill a tank in 6 h and 8 h. Coincide again after?", "24 h")],
                        ),
                    ],
                },
                {
                    "title": "Integers",
                    "notes": [
                        _n(
                            "Operations with Integers",
                            "Integers include positive, negative numbers and zero.",
                            "Add, subtract, multiply, divide integers and apply BODMAS.",
                            "Number line: moving right = add; left = subtract.\n"
                            "+3 + (−5) = −2; −4 − (−6) = 2.\n"
                            "Sign rules: (+)(+)=(+), (−)(−)=(+), (+)(−)=(−), (−)(+)=(−).\n"
                            "BODMAS: brackets, of, div, mult, add, sub.\n"
                            "6 + 2×(−3) = 0. (−2)² = 4 but −2² = −4.",
                            "Use number line and sign rules; follow BODMAS.",
                            [("Evaluate −7 + 12 − (−5).", "10"),
                             ("(−3)×(−4)÷(−2)?", "−6")],
                        ),
                    ],
                },
                {
                    "title": "Fractions",
                    "notes": [
                        _n(
                            "Fractions: Types and Operations",
                            "A fraction a/b (b≠0) represents part of a whole.",
                            "Classify, simplify, convert and perform the four operations on fractions.",
                            "Proper: num<den (3/4). Improper: num≥den (7/4). Mixed: 1¾.\n"
                            "Equivalent: 2/3 = 4/6. Simplify by HCF: 12/18 = 2/3.\n"
                            "Add/subtract: use LCM of denominators. 1/2 + 1/3 = 5/6.\n"
                            "Multiply: 2/3 × 3/4 = 1/2. Divide: multiply by reciprocal: 2/3 ÷ 4/5 = 5/6.",
                            "Common denominator for add/subtract; reciprocal for division.",
                            [("Simplify 18/24.", "3/4"),
                             ("3/4 − 1/6?", "7/12"),
                             ("2½ ÷ 1¼?", "2")],
                        ),
                    ],
                },
                {
                    "title": "Decimals",
                    "notes": [
                        _n(
                            "Decimals and Recurring Decimals",
                            "Decimals use place values tenths, hundredths, thousandths.",
                            "Convert fractions ↔ decimals, perform operations, round and identify recurring decimals.",
                            "0.375 → 3 tenths, 7 hundredths, 5 thousandths.\n"
                            "3/4 = 0.75; 0.125 = 1/8.\n"
                            "Align points for add/subtract; count decimal places for multiply: 0.3×0.4 = 0.12.\n"
                            "3.4567 to 2 d.p. = 3.46.\n"
                            "Recurring: 1/3 = 0.333...; 1/7 = 0.142857...",
                            "Align for add/subtract; count for multiply; recurring repeats forever.",
                            [("5/8 as decimal?", "0.625"),
                             ("0.36 as fraction?", "9/25")],
                        ),
                    ],
                },
                {
                    "title": "Squares and Square Roots",
                    "notes": [
                        _n(
                            "Perfect Squares and Square Roots",
                            "A square number is n×n; square root reverses this.",
                            "Identify perfect squares, find and estimate square roots.",
                            "Squares: 1,4,9,16,25,36,49,64,81,100.\n"
                            "√36 = 6. Perfect squares end in 0,1,4,5,6,9.\n"
                            "√50 between 7 and 8, ≈ 7.1. √200 between 14 and 15, ≈ 14.1.",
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
                            "Terms, Coefficients and Simplification",
                            "Algebra uses letters for numbers. Expressions combine variables, constants and operations.",
                            "Identify terms and coefficients, simplify, expand, substitute, factorize.",
                            "In 5x + 3y − 7: terms 5x,3y,−7; coefficients 5 and 3; constant −7.\n"
                            "Like terms: 3x and 5x. Simplify: 4x + 2y − x + 3y = 3x + 5y.\n"
                            "Expand: 2(3x − 4) = 6x − 8; (x+2)(x+3) = x² + 5x + 6.\n"
                            "Substitute x=4 in 2x+1 → 9.\n"
                            "Factorize: 6x + 9 = 3(2x + 3); x² + 5x + 6 = (x+2)(x+3).",
                            "Collect like terms, expand with distributive law, factorize common or quadratics.",
                            [("Simplify 7a − 3b + 2a + b.", "9a − 2b"),
                             ("Expand 3(2x − 5).", "6x − 15"),
                             ("Factorize x² − 9.", "(x−3)(x+3)")],
                        ),
                    ],
                },
                {
                    "title": "Rates, Ratio, Percentages and Proportion",
                    "notes": [
                        _n(
                            "Ratio, Rate, Percentage, Direct Proportion",
                            "Ratio compares same-kind quantities; rate compares different kinds; percentage is out of 100.",
                            "Simplify ratios, calculate rates and percentages, solve direct proportion.",
                            "Ratio: 12:18 = 2:3 (HCF 6).\n"
                            "Rate: 240 km in 4 h = 60 km/h.\n"
                            "Percentage: 15% of 240 = 36. Percentage increase: ((new−old)/old)×100%.\n"
                            "Direct proportion y = kx. 5 pens = KSh 75 → 8 pens = KSh 120.",
                            "Simplify ratios by HCF; % = part/whole×100; direct proportion scales by constant.",
                            [("Simplify 24:36.", "2:3"),
                             ("Speed for 180 km in 2.5 h?", "72 km/h"),
                             ("Increase 80 to 92 — % increase?", "15%")],
                        ),
                    ],
                },
                {
                    "title": "Length",
                    "notes": [
                        _n(
                            "Length, Perimeter, Area of Common Shapes",
                            "Length measures distance; perimeter is boundary length; area is surface covered.",
                            "Convert metric units and calculate perimeters and areas.",
                            "Units: 10 mm = 1 cm; 100 cm = 1 m; 1000 m = 1 km.\n"
                            "Perimeter: rect 2(l+w), square 4s, triangle a+b+c.\n"
                            "Area: square s², rect lw, triangle ½bh, parallelogram bh, trapezium ½(a+b)h.\n"
                            "Example: triangle base 10, height 6 → A = 30 cm².",
                            "Convert with powers of 10; triangle ½bh; trapezium ½(a+b)h.",
                            [("Area of triangle base 8, height 5?", "20 cm²"),
                             ("Perimeter of 7 m × 4 m rectangle?", "22 m")],
                        ),
                    ],
                },
                {
                    "title": "Area",
                    "notes": [
                        _n(
                            "Area of Compound Shapes",
                            "Compound shapes combine two or more simple shapes.",
                            "Compute areas of composite shapes by splitting.",
                            "Split into rectangles, triangles etc. and add/subtract areas.\n"
                            "Example: L-shape = rectangle 8×3 + rectangle 2×4 = 24 + 8 = 32 cm².",
                            "Break compound shape into simple shapes; add or subtract.",
                            [("Rectangle 10×4 plus triangle base 10, height 3 — total area?", "40 + 15 = 55 cm²")],
                        ),
                    ],
                },
                {
                    "title": "Volume and Capacity",
                    "notes": [
                        _n(
                            "Volume, Capacity, Density",
                            "Volume is space occupied; capacity is amount a container holds; density = mass/volume.",
                            "Convert volume/capacity units; compute volume, density and mass.",
                            "1 L = 1000 cm³; 1 m³ = 1000 L.\n"
                            "Cube V=s³; cuboid V=lwh.\n"
                            "Mass: 1000 mg = 1 g; 1000 g = 1 kg; 1000 kg = 1 tonne.\n"
                            "Density = mass/volume. Example: mass 200 g, volume 50 cm³ → 4 g/cm³.\n"
                            "Weight W = mg (g≈10).",
                            "1 L = 1000 cm³; V=lwh; density = m/V.",
                            [("Cuboid 6×4×3 volume?", "72 cm³"),
                             ("Mass 450 g, volume 90 cm³ density?", "5 g/cm³")],
                        ),
                    ],
                },
                {
                    "title": "Mass, Density and Weight",
                    "notes": [
                        _n(
                            "Mass, Weight and Density",
                            "Mass measures matter; weight is gravitational force; density = mass/volume.",
                            "Convert mass units and compute weight and density.",
                            "Weight = mass × g; mass constant, weight varies with g.\n"
                            "Example: mass 5 kg → weight ≈ 50 N on Earth (g=10).\n"
                            "Density example: 600 g / 120 cm³ = 5 g/cm³.",
                            "W = mg; density = m/V.",
                            [("Weight of 2 kg mass on Earth (g=10)?", "20 N"),
                             ("Density of 300 g occupying 60 cm³?", "5 g/cm³")],
                        ),
                    ],
                },
                {
                    "title": "Time",
                    "notes": [
                        _n(
                            "Time Units, 12/24-hour, Timetables, Time Zones",
                            "Time is measured in seconds, minutes, hours and days.",
                            "Convert units, convert 12↔24-hour clocks, calculate intervals and time zones.",
                            "60 s = 1 min; 60 min = 1 h; 24 h = 1 day.\n"
                            "3:45 p.m. = 15:45.\n"
                            "From 08:40 to 11:15 = 2 h 35 min.\n"
                            "Earth rotates 360° in 24 h → 15°/h → 1 h per 15° longitude.",
                            "12-hour ↔ 24-hour: add 12 to p.m. hours; 15° longitude = 1 hour.",
                            [("6:30 p.m. in 24-hour time?", "18:30"),
                             ("Lesson 09:15 lasting 1h 40m ends?", "10:55")],
                        ),
                    ],
                },
                {
                    "title": "Linear Equations",
                    "notes": [
                        _n(
                            "Simple, Bracketed and Fractional Linear Equations",
                            "A linear equation has a variable with power one.",
                            "Solve equations and form them from word problems.",
                            "3x+5=20 → x=5.\n"
                            "2(x−3)=10 → x=8.\n"
                            "x/2 + x/3 = 5 → multiply by 6 → 3x+2x=30 → x=6.\n"
                            "Word problem: number + 7 = 19 → x=12.",
                            "Same operation both sides; clear fractions with LCM.",
                            [("Solve 4x−7=21.", "x=7"),
                             ("Solve x/4 + 2 = 5.", "x=12")],
                        ),
                    ],
                },
                {
                    "title": "Commercial Arithmetic",
                    "notes": [
                        _n(
                            "Profit, Loss, Discount, Commission, Simple Interest",
                            "Commercial arithmetic covers money calculations in trade and finance.",
                            "Calculate profit/loss, discount, commission, simple interest and currency exchange.",
                            "Profit = SP−CP; %profit = (profit/CP)×100%.\n"
                            "Discount = rate × marked price.\n"
                            "Commission = rate × sales.\n"
                            "I = PRT/100. Example: 10 000, 8%, 3 yrs → 2 400.\n"
                            "Currency: multiply by rate.",
                            "I=PRT/100; profit vs cost price; discount vs marked price.",
                            [("SI on 20 000 at 5% for 4 yrs?", "4 000"),
                             ("Marked 800 discounted 15% → SP?", "680")],
                        ),
                    ],
                },
                {
                    "title": "Coordinates and Graphs",
                    "notes": [
                        _n(
                            "Cartesian Plane and Linear Graphs",
                            "The Cartesian plane uses x and y axes to locate points.",
                            "Plot points, draw linear graphs, read values.",
                            "Origin (0,0). Quadrants I–IV.\n"
                            "Line y = mx + c: m = gradient, c = y-intercept.\n"
                            "Gradient = (y₂−y₁)/(x₂−x₁).\n"
                            "y = 2x+1: plot (0,1), (2,5) and join.",
                            "Plot (x,y); line y=mx+c.",
                            [("Gradient between (0,1) and (2,5)?", "2"),
                             ("y-intercept of y=3x−2?", "−2")],
                        ),
                    ],
                },
                {
                    "title": "Angles and Plane Figures",
                    "notes": [
                        _n(
                            "Angle Types and Plane Figure Properties",
                            "Angles form where two rays meet; plane figures have side and angle properties.",
                            "Identify angle types and apply angle/triangle/quadrilateral properties.",
                            "Acute<90°, right=90°, obtuse 90–180°, straight=180°, reflex>180°.\n"
                            "Straight line = 180°, point = 360°, vertically opposite equal.\n"
                            "Parallel lines: corresponding (F), alternate (Z), co-interior (C=180°).\n"
                            "Triangle 180°; exterior angle = sum opposite interior.\n"
                            "Quadrilateral 360°.",
                            "180° line, 360° point, 180° triangle, 360° quadrilateral.",
                            [("Straight line 45°+x?", "135°"),
                             ("Triangle 50°,60° third?", "70°")],
                        ),
                    ],
                },
                {
                    "title": "Geometric Constructions",
                    "notes": [
                        _n(
                            "Constructions: Bisectors and Triangles",
                            "Constructions use ruler and compasses.",
                            "Construct angles, bisectors and triangles.",
                            "Perpendicular bisector: equal arcs from A and B above/below.\n"
                            "Angle bisector: arc cutting both arms, then equal arcs; join to vertex.\n"
                            "Triangle from SSS, SAS, ASA.",
                            "Equal-radius arcs for bisectors.",
                            [("How to bisect an angle?", "Draw arcs cutting both arms then join vertex to intersection."),
                             ("Constructing triangle needs how many sides/angles for SSS?", "Three sides")],
                        ),
                    ],
                },
                {
                    "title": "Scale Drawing",
                    "notes": [
                        _n(
                            "Scale, Bearings and Map Interpretation",
                            "Scale drawing represents real objects at a chosen ratio.",
                            "Use scales and bearings; interpret maps.",
                            "1:50 000 → 1 cm = 0.5 km.\n"
                            "4 cm on map = 2 km ground.\n"
                            "Bearings clockwise from North, 3-digit (e.g., 045°).",
                            "Scale converts map to ground; bearings clockwise from North.",
                            [("Map 1:100 000, 3 cm ground?", "3 km")],
                        ),
                    ],
                },
                {
                    "title": "Common Solids",
                    "notes": [
                        _n(
                            "Faces, Edges, Vertices of Solids",
                            "Solids are 3-D shapes.",
                            "Identify properties of common solids.",
                            "Cube/cuboid: 6 faces, 12 edges, 8 vertices.\n"
                            "Cylinder: 2 circular faces + curved; 2 edges.\n"
                            "Cone: 1 circular face + curved; 1 vertex.\n"
                            "Prism: uniform cross-section. Pyramid: apex + polygonal base.",
                            "Count faces, edges, vertices to classify solids.",
                            [("Faces of cube?", "6"),
                             ("Vertex count of cone?", "1")],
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
                            "Cubes, Cube Roots and Estimation",
                            "A cube is n×n×n; cube root reverses it.",
                            "Find cubes, cube roots and estimate.",
                            "1³=1, 2³=8, 3³=27, 4³=64, 5³=125.\n"
                            "∛64 = 4; ∛125 = 5.\n"
                            "∛30 between 3 and 4 ≈ 3.1.",
                            "Cube root undoes cubing.",
                            [("∛216?", "6"),
                             ("∛27?", "3")],
                        ),
                    ],
                },
                {
                    "title": "Reciprocals",
                    "notes": [
                        _n(
                            "Meaning and Operations",
                            "Reciprocal of a is 1/a.",
                            "Find reciprocals of fractions, decimals, integers.",
                            "Reciprocal of 4 is 1/4; of 3/5 is 5/3; of 0.5 is 2; of 0 undefined.\n"
                            "Dividing by a fraction = multiplying by its reciprocal: 2 ÷ 1/4 = 8.",
                            "Reciprocal flips numerator and denominator.",
                            [("Reciprocal of 2/7?", "7/2"),
                             ("2 ÷ 1/5?", "10")],
                        ),
                    ],
                },
                {
                    "title": "Indices and Logarithms",
                    "notes": [
                        _n(
                            "Laws of Indices, Standard Form, Logarithms",
                            "Indices are powers; logs are inverses.",
                            "Apply index laws, standard form and log laws.",
                            "aᵐ×aⁿ=aᵐ⁺ⁿ; aᵐ÷aⁿ=aᵐ⁻ⁿ; (aᵐ)ⁿ=aᵐⁿ; a⁰=1; a⁻ⁿ=1/aⁿ; a^(1/n)=ⁿ√a.\n"
                            "2³×2⁴=128; 5⁻²=1/25.\n"
                            "Standard form a×10ⁿ, 1≤a<10: 45 000 = 4.5×10⁴; 0.0032 = 3.2×10⁻³.\n"
                            "Log: log 100=2; log 1000=3; laws log(ab)=loga+logb; log(a/b)=loga−logb; log aⁿ=n log a.",
                            "Add indices for ×, subtract for ÷; logs turn products into sums.",
                            [("3⁴×3⁻²?", "9"),
                             ("0.00045 in std form?", "4.5×10⁻⁴"),
                             ("log 1000?", "3")],
                        ),
                    ],
                },
                {
                    "title": "Equations and Straight Lines",
                    "notes": [
                        _n(
                            "Simultaneous Equations and Gradients",
                            "Simultaneous equations are solved together; straight lines link algebra and geometry.",
                            "Solve by elimination and substitution; interpret gradients and intercepts.",
                            "2x+y=7, x−y=2 → add → 3x=9 → x=3 → y=1.\n"
                            "Line y = mx + c; gradient = (y₂−y₁)/(x₂−x₁).\n"
                            "Parallel lines have equal gradient.",
                            "Eliminate one variable, solve, substitute; y=mx+c describes a line.",
                            [("Solve x+y=10, x−y=2.", "x=6, y=4"),
                             ("Gradient between (1,2) and (4,8)?", "2")],
                        ),
                    ],
                },
                {
                    "title": "Reflection and Congruence",
                    "notes": [
                        _n(
                            "Reflection, Lines of Symmetry, Congruence Tests",
                            "Reflection flips a shape across a line; congruent shapes match exactly.",
                            "Reflect figures, identify lines of symmetry, apply congruence tests.",
                            "Mirror line is perpendicular bisector of point-image segments.\n"
                            "Reflect (2,3) in x-axis → (2,−3); y-axis → (−2,3).\n"
                            "Symmetry: square 4, rectangle 2, equilateral triangle 3, circle infinite.\n"
                            "Congruence tests: SSS, SAS, ASA, RHS.",
                            "Reflection flips; congruent shapes match (SSS,SAS,ASA,RHS).",
                            [("Reflect (4,−1) in x-axis?", "(4,1)"),
                             ("Lines of symmetry of square?", "4")],
                        ),
                    ],
                },
                {
                    "title": "Rotation",
                    "notes": [
                        _n(
                            "Rotation: Centre, Angle, Direction",
                            "Rotation turns a shape about a fixed centre.",
                            "Find centre, angle and direction of rotation.",
                            "Rotation described by centre, angle, direction.\n"
                            "About origin: 90°cw: (x,y)→(y,−x); 90°ccw: (x,y)→(−y,x); 180°: (x,y)→(−x,−y).\n"
                            "Example: (3,2) 90°cw → (2,−3).\n"
                            "Centre = intersection of perpendicular bisectors of point-image segments.",
                            "Use centre+angle+direction; (x,y)→(y,−x) for 90° cw.",
                            [("Rotate (2,5) 90° ccw about origin?", "(−5,2)"),
                             ("180° of (4,1)?", "(−4,−1)")],
                        ),
                    ],
                },
                {
                    "title": "Similarity and Enlargement",
                    "notes": [
                        _n(
                            "Similarity, Scale Factors, Area & Volume Ratios",
                            "Similar figures have same shape, possibly different size.",
                            "Use scale factors and length/area/volume ratios.",
                            "Length ratio k; area ratio k²; volume ratio k³.\n"
                            "Enlargement: centre + factor k.\n"
                            "Sides 3,4,5 with k=2 → 6,8,10; area ×4.",
                            "Lengths scale k, areas k², volumes k³.",
                            [("Scale factor 3 → area ratio?", "9:1"),
                             ("Square side 4 enlarged k=2 → area?", "64 cm²")],
                        ),
                    ],
                },
                {
                    "title": "Pythagoras' Theorem",
                    "notes": [
                        _n(
                            "a² + b² = c²",
                            "In a right triangle, hypotenuse² = sum of squares of the other sides.",
                            "Find unknown sides and solve real problems.",
                            "a=3,b=4 → c=5; c=13,a=5 → b=12.\n"
                            "Applications: ladders, diagonals.\n"
                            "Triples: (3,4,5), (5,12,13), (8,15,17).",
                            "a²+b²=c² links right triangle sides.",
                            [("c if a=6, b=8?", "10"),
                             ("b if c=17, a=8?", "15")],
                        ),
                    ],
                },
                {
                    "title": "Trigonometry I (SOH CAH TOA)",
                    "notes": [
                        _n(
                            "Basic Trigonometric Ratios",
                            "Trig ratios relate sides to acute angles in right triangles.",
                            "Use sin, cos, tan to find sides and angles.",
                            "sinθ=opp/hyp; cosθ=adj/hyp; tanθ=opp/adj.\n"
                            "Example: opp=3,hyp=5 → sinθ=0.6 → θ≈36.9°.\n"
                            "adj=4,opp=3 → tanθ=0.75.",
                            "SOH CAH TOA; inverse to find angles.",
                            [("tanθ if opp=4, adj=3?", "4/3"),
                             ("θ if sinθ=0.5?", "30°")],
                        ),
                    ],
                },
                {
                    "title": "Area of a Triangle",
                    "notes": [
                        _n(
                            "Area Formulas including Trig Area",
                            "Area = ½ × base × height; with trig: ½ab sinC.",
                            "Calculate triangle areas in various situations.",
                            "A = ½bh; A = ½ab sinC.\n"
                            "Example: a=6, b=8, C=30° → A = ½×6×8×0.5 = 12.",
                            "Use ½bh or ½ab sinC.",
                            [("a=4, b=5, C=90°?", "10"),
                             ("base 10, height 4?", "20")],
                        ),
                    ],
                },
                {
                    "title": "Area of Quadrilaterals and Other Polygons",
                    "notes": [
                        _n(
                            "Quadrilaterals and Regular Polygons",
                            "Each quadrilateral has an area formula; regular polygons use perimeter and apothem.",
                            "Compute areas of quadrilaterals and regular polygons.",
                            "Parallelogram: bh. Rhombus: ½d₁d₂. Trapezium: ½(a+b)h.\n"
                            "Regular polygon: ½ × perimeter × apothem.\n"
                            "Compound: split into known shapes.",
                            "Each shape has its own formula; regular polygon = ½ P a.",
                            [("Trapezium a=6,b=10,h=5 area?", "40"),
                             ("Rhombus d₁=6,d₂=8 area?", "24")],
                        ),
                    ],
                },
                {
                    "title": "Area of Parts of a Circle",
                    "notes": [
                        _n(
                            "Circumference, Sectors, Segments",
                            "Circle area = πr²; circumference = 2πr; sectors/segments use θ/360.",
                            "Compute circle, semicircle, sector, arc and segment areas.",
                            "A = πr²; C = 2πr; r=7 → A = 154 (π=22/7).\n"
                            "Sector area = θ/360×πr²; arc = θ/360×2πr.\n"
                            "Segment = sector − triangle.",
                            "Use πr² and 2πr; sector θ/360 fraction.",
                            [("Area r=5 (π=3.14)?", "78.5 cm²"),
                             ("Sector 60° r=6?", "≈18.84 cm²")],
                        ),
                    ],
                },
                {
                    "title": "Surface Area of Solids",
                    "notes": [
                        _n(
                            "Surface Areas",
                            "Surface area is the total area of exposed faces.",
                            "Compute SA for cubes, cuboids, cylinders, cones, spheres, pyramids.",
                            "Cube 6s²; cuboid 2(lw+lh+wh); cylinder 2πr²+2πrh; cone πr²+πrl; sphere 4πr².\n"
                            "Prism SA = 2×base area + lateral area.\n"
                            "Pyramid SA = base + ½ perimeter×slant.",
                            "Match formulas to solid; watch for missing faces in open solids.",
                            [("SA of sphere r=7 (π=22/7)?", "616 cm²"),
                             ("SA cube side 3?", "54 cm²")],
                        ),
                    ],
                },
                {
                    "title": "Volume of Solids",
                    "notes": [
                        _n(
                            "Volumes",
                            "Volume measures space occupied.",
                            "Compute volumes for prisms, cylinders, cones, pyramids, spheres.",
                            "V = cross-section×length (prism); cylinder πr²h; cone ⅓πr²h; pyramid ⅓ base×height; sphere 4/3 πr³.\n"
                            "Example cylinder r=7, h=10 → 1540 cm³.",
                            "Match formulas; cones/pyramids have ⅓.",
                            [("Cylinder r=3, h=7 (π=3.14)?", "≈197.8 cm³"),
                             ("Sphere r=3 (π=3.14)?", "≈113.04 cm³")],
                        ),
                    ],
                },
                {
                    "title": "Quadratic Expressions and Equations",
                    "notes": [
                        _n(
                            "Quadratics: Expand, Factorize, Solve",
                            "Quadratics have x²; equations set to zero, max two roots.",
                            "Expand, factorize and solve quadratic equations.",
                            "(x+2)(x+3)=x²+5x+6.\n"
                            "x²+5x+6=0 → (x+2)(x+3)=0 → x=−2 or −3.\n"
                            "x²−9=(x−3)(x+3).\n"
                            "Word problem: x(x+1)=30 → x=5.",
                            "Factorize to find roots; formula if needed.",
                            [("Solve x²−7x+10=0.", "x=2 or 5"),
                             ("Factorize x²−16.", "(x−4)(x+4)")],
                        ),
                    ],
                },
                {
                    "title": "Linear Inequalities",
                    "notes": [
                        _n(
                            "Inequalities and Number Lines",
                            "Inequalities use <, ≤, >, ≥.",
                            "Solve linear inequalities and represent on number lines.",
                            "3x−4<11 → 3x<15 → x<5.\n"
                            "−2x≥6 → x≤−3 (flip sign).\n"
                            "Number line open circle for <, closed for ≤.",
                            "Solve like equations; flip sign for negative multiplication/division.",
                            [("Solve 5−2x>1.", "x<2"),
                             ("x≥−1 on number line?", "Closed circle at −1 shaded right")],
                        ),
                    ],
                },
                {
                    "title": "Linear Motion",
                    "notes": [
                        _n(
                            "Distance, Speed, Time and Graphs",
                            "Motion along a straight line is described by distance, speed, time.",
                            "Use speed = distance/time and interpret graphs.",
                            "Speed = d/t; avg speed = total distance ÷ total time.\n"
                            "240 km in 3 h → 80 km/h.\n"
                            "Distance-time gradient = speed; speed-time gradient = acceleration, area = distance.",
                            "d = st; average speed uses totals; gradients give speed/acceleration.",
                            [("150 km in 2 h speed?", "75 km/h"),
                             ("100 m in 12.5 s speed?", "8 m/s")],
                        ),
                    ],
                },
                {
                    "title": "Statistics",
                    "notes": [
                        _n(
                            "Mean, Median, Mode, Range and Charts",
                            "Statistics summarizes numerical data.",
                            "Build frequency tables and calculate measures; draw bar/pie charts.",
                            "Mean = sum ÷ count; median = middle; mode = most frequent; range = max−min.\n"
                            "4,7,9,4,6 → mean 6, median 6, mode 4, range 5.\n"
                            "Pie angle = freq/total×360°.\n"
                            "Histogram bars touch; frequency = area.",
                            "Mean, median, mode, range; pie charts use freq/total×360°.",
                            [("Mean 2,4,6,8,10?", "6"),
                             ("Mode 3,3,5,7,3?", "3"),
                             ("Pie 10 out of 40?", "90°")],
                        ),
                    ],
                },
                {
                    "title": "Angle Properties of a Circle",
                    "notes": [
                        _n(
                            "Circle Theorems",
                            "Angle properties relate arcs, chords, centre and circumference.",
                            "Apply circle theorems.",
                            "Angle at centre = 2× angle at circumference on same arc.\n"
                            "Angle in semicircle = 90°.\n"
                            "Angles in same segment equal.\n"
                            "Cyclic quadrilateral opposite angles sum 180°.\n"
                            "Perpendicular from centre bisects chord.\n"
                            "Tangent ⊥ radius at point of contact.",
                            "Centre double circumference; semicircle 90°; cyclic quad opposite 180°.",
                            [("Circumference angle 40° → centre angle?", "80°"),
                             ("Cyclic quad opposite of 110°?", "70°")],
                        ),
                    ],
                },
                {
                    "title": "Vectors",
                    "notes": [
                        _n(
                            "Vector Notation and Operations",
                            "Vectors have magnitude and direction; scalars magnitude only.",
                            "Use vector notation, add, scalar-multiply, find magnitude.",
                            "Column vector (x, y); magnitude = √(x²+y²).\n"
                            "(2,3)+(4,−1)=(6,2).\n"
                            "3(2,−1)=(6,−3).\n"
                            "Position vector OP = (x, y).\n"
                            "|(3,4)| = 5.",
                            "Add component-wise; magnitude = √(x²+y²).",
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
                            "Completing the Square, Formula, Nature of Roots",
                            "Not all quadratics factorize; formula and completing square always work.",
                            "Solve quadratics by completing square and formula; determine nature of roots.",
                            "Formula x=(−b±√(b²−4ac))/2a.\n"
                            "x²+4x+3=0 → x=−1 or −3.\n"
                            "Complete square: x²+6x+2=0 → (x+3)²=7 → x=−3±√7.\n"
                            "Discriminant D=b²−4ac: D>0 two real; D=0 one repeated; D<0 none.\n"
                            "Parabola y=ax²+bx+c opens up if a>0.",
                            "Formula/completing square; discriminant gives nature of roots.",
                            [("Formula solve x²−5x+6=0.", "x=2 or 3"),
                             ("Discriminant x²+2x+5=0?", "−16, no real roots")],
                        ),
                    ],
                },
                {
                    "title": "Approximation and Errors",
                    "notes": [
                        _n(
                            "Significant Figures, Errors and Bounds",
                            "Approximations round values; errors measure differences.",
                            "Round to s.f./d.p.; compute absolute and % errors and bounds.",
                            "45 372 to 3 s.f. = 45 400; 0.004576 to 2 s.f. = 0.0046.\n"
                            "Absolute error = |approx − exact|; % error = abs/exact ×100%.\n"
                            "Bounds for 5.6 (1 d.p.): 5.55 and 5.65.",
                            "±½ unit for bounds; error formulas.",
                            [("0.006789 to 2 s.f.?", "0.0068"),
                             ("12 to nearest whole bounds?", "11.5 and 12.5")],
                        ),
                    ],
                },
                {
                    "title": "Surds",
                    "notes": [
                        _n(
                            "Simplifying Surds and Rationalization",
                            "A surd is an irrational root like √2.",
                            "Simplify surds and rationalize denominators.",
                            "√12=2√3; √50=5√2.\n"
                            "3√2+5√2=8√2; √2+√3 cannot combine.\n"
                            "2√3×3√2=6√6.\n"
                            "1/√2 = √2/2; 1/(3−√2) = (3+√2)/7.",
                            "Simplify by perfect squares; rationalize with conjugate.",
                            [("√72?", "6√2"),
                             ("2/√5 rationalized?", "2√5/5")],
                        ),
                    ],
                },
                {
                    "title": "Trigonometry II",
                    "notes": [
                        _n(
                            "Identities, Sine Rule, Cosine Rule",
                            "Identities relate ratios; sine/cosine rules solve non-right triangles.",
                            "Use identities, sine rule, cosine rule and area formula.",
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
                    "title": "Further Logarithms",
                    "notes": [
                        _n(
                            "Log Laws, Change of Base, Log Equations",
                            "Logs solve exponential equations; further laws and change of base.",
                            "Apply laws, change base and solve log equations.",
                            "log(ab)=loga+logb; log(a/b)=loga−logb; log aⁿ=n log a.\n"
                            "Change base log_b a = log a / log b.\n"
                            "log₂x=3 → x=8; log x+log4=2 → x=25.\n"
                            "2ˣ=16 → x=4.",
                            "Use laws to combine/split; change base for other bases.",
                            [("log₃x=2?", "x=9"),
                             ("log8+log125?", "3")],
                        ),
                    ],
                },
                {
                    "title": "Commercial Arithmetic II",
                    "notes": [
                        _n(
                            "Compound Interest, Depreciation, Hire Purchase",
                            "Advanced money calculations.",
                            "Compute CI, depreciation, hire purchase and exchange.",
                            "A = P(1+r/100)ⁿ; depreciation A = P(1−r/100)ⁿ.\n"
                            "Hire purchase: deposit + balance/instalments.\n"
                            "10 000 at 10% for 2 yrs CI = 2 100.",
                            "Compound growth factor (1±r/100)ⁿ.",
                            [("CI on 5 000 at 10% for 2 yrs?", "1 050"),
                             ("80 000 dep 25% 2 yrs?", "45 000")],
                        ),
                    ],
                },
                {
                    "title": "Circle Chords and Tangents",
                    "notes": [
                        _n(
                            "Chord and Tangent Theorems",
                            "Chord/tangent properties solve circle problems.",
                            "Apply chord/tangent theorems.",
                            "Perpendicular from centre bisects chord.\n"
                            "Equal chords → equal centre angles.\n"
                            "Tangent ⊥ radius; tangents from external point equal.\n"
                            "Angle between tangent and chord = angle in alternate segment.",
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
                            "Matrix Operations, Determinant, Inverse",
                            "A matrix is a rectangular array; operations follow rules.",
                            "Add, subtract, multiply; find determinants and inverses.",
                            "[[1,2],[3,4]]×[[5],[6]]=[[17],[39]].\n"
                            "det([[a,b],[c,d]])=ad−bc.\n"
                            "Inverse = (1/det)[[d,−b],[−c,a]].\n"
                            "Identity [[1,0],[0,1]].",
                            "Row×column; det=ad−bc; inverse = adjugate/det.",
                            [("det [[3,2],[4,5]]?", "7"),
                             ("I×[[7],[9]]?", "[[7],[9]]")],
                        ),
                    ],
                },
                {
                    "title": "Formulae and Variation",
                    "notes": [
                        _n(
                            "Changing Subject and Variation Types",
                            "Formulae relate variables; variation describes proportionality.",
                            "Change subject and solve direct, inverse, joint, partial variation.",
                            "y=(x+3)/2 → x=2y−3.\n"
                            "Direct y=kx; inverse y=k/x; joint y=kxz; partial y=k₁x+k₂z.\n"
                            "y=12 when x=4 → k=3 → y=3x.",
                            "Find k from data, write equation, then solve.",
                            [("y∝x, y=15 when x=5 → y when x=8?", "24"),
                             ("x as subject of y=3x−5?", "x=(y+5)/3")],
                        ),
                    ],
                },
                {
                    "title": "Sequences and Series",
                    "notes": [
                        _n(
                            "Arithmetic and Geometric Sequences",
                            "Sequences are ordered lists; series is their sum.",
                            "Find nth terms and sums of AP/GP.",
                            "AP: aₙ=a+(n−1)d; Sₙ=n/2[2a+(n−1)d].\n"
                            "2,5,8... 10th term = 29; S₁₀=155.\n"
                            "GP: aₙ=a rⁿ⁻¹; Sₙ=a(rⁿ−1)/(r−1).\n"
                            "3,6,12... 5th = 48.",
                            "AP adds d; GP multiplies by r.",
                            [("10th of 4,7,10...?", "31"),
                             ("Sum first 5 of 1,2,4,8...?", "31")],
                        ),
                    ],
                },
                {
                    "title": "Vectors II",
                    "notes": [
                        _n(
                            "Position Vectors, Ratios, Geometry",
                            "Vector geometry uses position vectors and ratios.",
                            "Use position vectors, ratio division and geometric proofs.",
                            "AB = OB−OA.\n"
                            "P divides AB in m:n → OP=(nOA+mOB)/(m+n).\n"
                            "A(1,2), B(7,8), ratio 1:2 → P=(3,4).\n"
                            "Collinear if vectors are parallel.",
                            "AB=OB−OA; ratio division uses weighted average.",
                            [("A(2,1), B(8,7) → AB?", "(6,6)"),
                             ("Midpoint (2,4) and (6,8)?", "(4,6)")],
                        ),
                    ],
                },
                {
                    "title": "Binomial Expansion",
                    "notes": [
                        _n(
                            "Pascal's Triangle and nCr",
                            "The binomial theorem expands (a+b)ⁿ.",
                            "Expand and find specific terms.",
                            "Pascal: 1; 1 1; 1 2 1; 1 3 3 1; 1 4 6 4 1.\n"
                            "(x+2)³ = x³+6x²+12x+8.\n"
                            "C(n,k) = n!/[k!(n−k)!].\n"
                            "3rd term of (1+x)⁵ = 10x².",
                            "Use Pascal/nCr for coefficients.",
                            [("Expand (x+1)⁴.", "x⁴+4x³+6x²+4x+1"),
                             ("Coeff of x² in (1+x)⁵?", "10")],
                        ),
                    ],
                },
                {
                    "title": "Probability",
                    "notes": [
                        _n(
                            "Probability Rules and Tree Diagrams",
                            "Probability ranges 0–1; P(E) = favourable/total.",
                            "Compute probabilities; use trees; apply OR/AND rules.",
                            "P(even die) = 3/6 = 1/2.\n"
                            "Mutually exclusive: P(A or B)=P(A)+P(B).\n"
                            "Independent: P(A and B)=P(A)×P(B).\n"
                            "P(head and 6) = 1/12.\n"
                            "Complement: P(not E)=1−P(E).",
                            "OR adds (mutually exclusive); AND multiplies (independent).",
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
                            "Combined Proportions and Work Problems",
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
                            "Transformation Matrices",
                            "Matrices represent plane transformations.",
                            "Use matrices for reflection, rotation, enlargement, translation and combine them.",
                            "Reflection x-axis: [[1,0],[0,−1]]; y-axis: [[−1,0],[0,1]].\n"
                            "Rot 90° ccw: [[0,−1],[1,0]]; 180°: [[−1,0],[0,−1]].\n"
                            "Enlargement k: [[k,0],[0,k]].\n"
                            "Translation = vector add.\n"
                            "Combined: multiply matrices in order.",
                            "Each transformation has a 2×2 matrix; multiply by position vector.",
                            [("Reflect (5,2) y-axis by matrix?", "(−5,2)"),
                             ("Enlarge (3,4) by 2?", "(6,8)")],
                        ),
                    ],
                },
                {
                    "title": "Statistics II",
                    "notes": [
                        _n(
                            "Grouped Data, Mean, Median, Quartiles, Ogive",
                            "Grouped data uses class intervals and midpoints.",
                            "Compute mean, median, quartiles; draw histograms and ogives.",
                            "Mean = Σfx/Σf.\n"
                            "Example: classes 10-19,20-29,30-39 freq 3,7,5 → mean 25.83.\n"
                            "Median class by cumulative frequency.\n"
                            "Median = L + [(N/2−cf)/f]×c.\n"
                            "Q₁ at N/4, Q₂ N/2, Q₃ 3N/4.\n"
                            "Histogram: frequency = area; ogive: median at N/2.",
                            "Midpoints for mean; median class from cumulative frequency; ogive reads median.",
                            [("Midpoint of 40-49?", "44.5"),
                             ("N=40 median at cumulative frequency?", "20")],
                        ),
                    ],
                },
                {
                    "title": "Loci",
                    "notes": [
                        _n(
                            "Common Loci and Intersections",
                            "A locus is the set of all points satisfying a condition.",
                            "Describe/construct loci and their intersections.",
                            "Circle: fixed distance r from point P.\n"
                            "Perpendicular bisector: equidistant from two points.\n"
                            "Angle bisector: equidistant from two intersecting lines.\n"
                            "Parallel lines: fixed distance d from a line.\n"
                            "Intersection = points satisfying both.",
                            "Circle, perpendicular bisector, angle bisector, parallel lines.",
                            [("Locus equidistant from A and B?", "Perpendicular bisector"),
                             ("Locus 4 cm from P?", "Circle radius 4 cm")],
                        ),
                    ],
                },
                {
                    "title": "Trigonometry III",
                    "notes": [
                        _n(
                            "Bearings, Elevation, Depression, 3D Trig",
                            "Bearings give direction; elevation/depression measure vertical angles.",
                            "Solve bearing problems; compute elevation/depression; 3D trig.",
                            "Bearings clockwise from North, 3 digits.\n"
                            "Back bearing = forward ± 180°.\n"
                            "Elevation: angle up; depression: angle down.\n"
                            "Observer 20 m, elevation 30° → height 20 tan30° ≈ 11.55 m.\n"
                            "3D: right triangles in space.",
                            "Bearings clockwise from North; tanθ = opp/adj for heights.",
                            [("Bearing of SE as 3 digits?", "135°"),
                             ("Observer 10 m, elev 45° → height?", "10 m")],
                        ),
                    ],
                },
                {
                    "title": "Three-Dimensional Geometry",
                    "notes": [
                        _n(
                            "Distances and Angles in 3D",
                            "3D coordinates extend to (x,y,z); distances use Pythagoras in space.",
                            "Find distances and angles in 3D.",
                            "d = √[(x₂−x₁)²+(y₂−y₁)²+(z₂−z₁)²].\n"
                            "(0,0,0) to (2,3,6) → 7.\n"
                            "Space diagonal √(l²+w²+h²).",
                            "Three squared differences for distance; space diag √(l²+w²+h²).",
                            [("Distance (1,2,2) to (4,6,14)?", "13"),
                             ("Space diagonal side 3?", "3√3≈5.20 cm")],
                        ),
                    ],
                },
                {
                    "title": "Longitudes and Latitudes",
                    "notes": [
                        _n(
                            "Distances along Meridians, Equator, Parallels and Time",
                            "Latitude/longitude define positions on Earth.",
                            "Calculate distances and time differences.",
                            "1° latitude ≈ 111 km; 1° equator ≈ 111 km.\n"
                            "Parallel distance = Δlong × 111 × cos(latitude).\n"
                            "Time: 15° = 1 hour; East ahead.\n"
                            "0°→10°N = 1110 km.\n"
                            "30°E is 2 h ahead of 0°.",
                            "111 km per degree; cos(lat) on parallels; 15°=1 hour.",
                            [("Distance 5°N to 15°N?", "1110 km"),
                             ("Time diff 0° and 45°E?", "3 h")],
                        ),
                    ],
                },
                {
                    "title": "Linear Programming",
                    "notes": [
                        _n(
                            "Constraints, Feasible Region, Optimisation",
                            "Linear programming optimises an objective subject to constraints.",
                            "Form inequalities, graph feasible region, optimise.",
                            "Variables → inequalities → graph → test corner points.\n"
                            "Maximise P=3x+2y with x+y≤4, x,y≥0.\n"
                            "Corners (0,0)→0, (4,0)→12, (0,4)→8, (2,2)→10; max 12 at (4,0).",
                            "Graph constraints; optimum at a corner point.",
                            [("Why corner points?", "Optimum at a vertex."),
                             ("Max P=x+2y, x+y≤6?", "12 at (0,6)")],
                        ),
                    ],
                },
                {
                    "title": "Differentiation",
                    "notes": [
                        _n(
                            "Derivatives, Gradients, Stationary Points",
                            "Differentiation measures rate of change and curve gradient.",
                            "Differentiate polynomials, find stationary points and applications.",
                            "y=xⁿ → dy/dx = nxⁿ⁻¹.\n"
                            "y=3x² → 6x; y=5x³+2x → 15x²+2.\n"
                            "Stationary: dy/dx=0. y=x²−4x → x=2, y=−4 (min).\n"
                            "Second derivative >0 min, <0 max.\n"
                            "velocity = ds/dt; acceleration = dv/dt.",
                            "Power rule; stationary at dy/dx=0; second derivative classifies.",
                            [("dy/dx of 5x³?", "15x²"),
                             ("dy/dx of 4x+7?", "4"),
                             ("Stationary of y=x²−6x?", "x=3, y=−9 min")],
                        ),
                    ],
                },
                {
                    "title": "Area Approximation",
                    "notes": [
                        _n(
                            "Trapezium Rule and Strip Approximations",
                            "Areas under curves can be approximated using strips.",
                            "Estimate areas with trapezium rule; discuss errors.",
                            "Area ≈ ½h[y₀+2(y₁+...+yₙ₋₁)+yₙ].\n"
                            "Example y=x² from 0 to 2 with h=1: ½(1)[0+2(1)+4]=3.\n"
                            "Smaller h → better accuracy.",
                            "Trapezium rule sums strips; smaller h improves accuracy.",
                            [("Formula?", "½h[y₀+2Σinterior+yₙ]"),
                             ("h=0.5 over 0 to 2 → strips?", "4")],
                        ),
                    ],
                },
                {
                    "title": "Integration",
                    "notes": [
                        _n(
                            "Indefinite and Definite Integrals",
                            "Integration reverses differentiation; used for area under curves.",
                            "Find indefinite and definite integrals; compute areas.",
                            "∫xⁿ dx = xⁿ⁺¹/(n+1)+c.\n"
                            "∫3x² dx = x³+c.\n"
                            "∫[a to b] f(x)dx = F(b)−F(a).\n"
                            "∫[0 to 2] x² dx = 8/3 ≈ 2.67.\n"
                            "Area = ∫[a to b] y dx.",
                            "Raise power, divide; definite via F(b)−F(a).",
                            [("∫4x³ dx?", "x⁴+c"),
                             ("Area y=x from 0 to 3?", "4.5 square units")],
                        ),
                    ],
                },
            ],
        },
    ],
}