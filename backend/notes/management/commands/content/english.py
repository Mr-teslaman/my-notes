# backend/notes/management/commands/content/english.py
# Complete Kenyan Secondary English curriculum (Forms 1-4)
# Organized into five learning areas: Listening and Speaking, Grammar,
# Reading, Writing, Literature and Study Skills.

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
    "name": "English",
    "icon": "📖",
    "description": "Listening and Speaking, Grammar, Reading, Writing, Literature and Study Skills for Kenyan secondary school (Forms 1-4).",
    "topics": [
        # ================================================================
        # FORM 1
        # ================================================================
        {
            "title": "Form 1 - Listening, Grammar, Reading, Writing and Literature",
            "subtopics": [
                {
                    "title": "Listening and Speaking",
                    "notes": [
                        _n(
                            "English Vowel and Consonant Sounds",
                            "English uses vowel sounds and consonant sounds to form words.",
                            "Identify vowel and consonant sounds and pronounce words correctly.",
                            "VOWEL SOUNDS: short (cat, pen, sit, hot, cup) and long (cart, see, moon).\n"
                            "CONSONANT SOUNDS: b, d, f, g, k, l, m, n, p, r, s, t, v, w, z.\n"
                            "Problematic sounds for many learners: /θ/ in 'think', /ð/ in 'this', /ʃ/ in 'she', /tʃ/ in 'church'.",
                            "Vowels carry voice; consonants shape sounds; practise problematic sounds.",
                            [("Which sound begins 'think'?", "/θ/"),
                             ("Name two long vowel sounds.", "/ɑː/ and /iː/")],
                        ),
                        _n(
                            "Pronunciation, Tongue Twisters and Listening Comprehension",
                            "Pronunciation is how sounds and stress are produced; listening comprehension tests understanding of spoken text.",
                            "Pronounce words clearly and answer comprehension questions from spoken passages.",
                            "PRONUNCIATION: stress the correct syllable (TA-ble, not ta-BLE).\n"
                            "TONGUE TWISTER: 'She sells sea shells by the sea shore.'\n"
                            "LISTENING COMPREHENSION: listen for main idea, details, sequence and speaker's tone.",
                            "Practise stress and sounds; listen for main idea and details.",
                            [("Which syllable is stressed in 'record' (noun)?", "First (RE-cord)"),
                             ("What does listening comprehension test?", "Understanding of spoken text")],
                        ),
                        _n(
                            "Oral Narratives, Riddles, Debate and Courteous Language",
                            "Oral skills include storytelling, riddles, debate and polite communication.",
                            "Perform oral narratives, solve riddles, debate and use courteous language.",
                            "ORAL NARRATIVE: teller + audience; uses gestures, tone and repetition.\n"
                            "RIDDLE: 'I have cities but no houses...' → a map.\n"
                            "DEBATE: motion, proposer, opposer, points, rebuttal.\n"
                            "COURTEOUS LANGUAGE: 'Please', 'Thank you', 'Excuse me', 'May I...?'\n"
                            "NON-VERBAL: gestures, facial expression, posture, eye contact.",
                            "Oral skills combine words, tone and body language.",
                            [("Name one courteous phrase.", "Please / Thank you / Excuse me"),
                             ("What is a debate motion?", "The topic being argued")],
                        ),
                    ],
                },
                {
                    "title": "Grammar",
                    "notes": [
                        _n(
                            "Common and Proper Nouns; Countable and Uncountable Nouns",
                            "Nouns name people, places, things and ideas.",
                            "Identify common/proper nouns and countable/uncountable nouns.",
                            "COMMON: boy, city, dog. PROPER: Kenya, John, Nairobi (capitalized).\n"
                            "COUNTABLE: one book, two books. UNCOUNTABLE: water, rice, information (no plural).\n"
                            "Proper nouns always begin with a capital letter.",
                            "Proper nouns are capitalized; uncountable nouns have no plural.",
                            [("Classify 'Nairobi'.", "Proper noun"),
                             ("Is 'information' countable?", "No, uncountable")],
                        ),
                        _n(
                            "Pronouns and Personal Pronouns",
                            "Pronouns replace nouns to avoid repetition.",
                            "Use personal and other pronouns correctly.",
                            "PERSONAL: I, you, he, she, it, we, they; me, him, her, us, them.\n"
                            "Subject pronouns do the action; object pronouns receive it.\n"
                            "Example: Mary loves her dog. 'Mary' is a noun; 'her' is a pronoun.",
                            "Subject pronouns act; object pronouns receive.",
                            [("Replace 'John' with a pronoun.", "He"),
                             ("Identify the pronoun in 'They play.'", "They")],
                        ),
                        _n(
                            "Verbs: Main and Auxiliary Verbs",
                            "Verbs show action or state; auxiliary verbs help main verbs.",
                            "Distinguish main and auxiliary verbs and use them correctly.",
                            "MAIN VERB: carries meaning (read, write, play).\n"
                            "AUXILIARY: be, have, do, will, can, may, shall, must.\n"
                            "Example: She is reading. 'reading' is main; 'is' is auxiliary.",
                            "Auxiliaries help form tenses, negatives and questions.",
                            [("Which is auxiliary: 'She has finished'?", "has"),
                             ("Main verb in 'They are playing'?", "playing")],
                        ),
                        _n(
                            "Adjectives, Adverbs, Prepositions, Conjunctions and Articles",
                            "These words describe, connect and specify nouns and verbs.",
                            "Use adjectives, adverbs, prepositions, conjunctions and articles correctly.",
                            "ADJECTIVE describes noun: a tall boy.\n"
                            "ADVERB describes verb/adjective: runs quickly; very tall.\n"
                            "PREPOSITION shows relation: in, on, under, between.\n"
                            "CONJUNCTION joins: and, but, or, because, although.\n"
                            "ARTICLES: a, an, the. Use 'an' before vowel sounds (an apple).",
                            "Adjectives describe nouns; adverbs describe actions; articles specify.",
                            [("Identify the adjective: 'a beautiful flower'.", "beautiful"),
                             ("Which article before 'hour'?", "an (vowel sound)")],
                        ),
                        _n(
                            "Singular/Plural, Subject-Verb Agreement and Simple Tenses",
                            "Nouns change for number; verbs agree with subjects; tenses show time.",
                            "Use plurals, subject-verb agreement and simple present/past/future tenses.",
                            "PLURALS: book→books; box→boxes; child→children; leaf→leaves.\n"
                            "AGREEMENT: He plays. They play. She does not read.\n"
                            "SIMPLE PRESENT: She reads every day.\n"
                            "SIMPLE PAST: She read yesterday.\n"
                            "SIMPLE FUTURE: She will read tomorrow.",
                            "Third-person singular present adds -s; tenses show time.",
                            [("Correct: 'She read every day.'", "She reads every day."),
                             ("Make a question: 'He plays football.'", "Does he play football?")],
                        ),
                    ],
                },
                {
                    "title": "Reading",
                    "notes": [
                        _n(
                            "Reading Aloud, Silent Reading and Reading Comprehension",
                            "Reading aloud develops fluency; silent reading builds speed; comprehension checks understanding.",
                            "Read fluently and answer comprehension questions.",
                            "READING ALOUD: observe punctuation, stress and intonation.\n"
                            "SILENT READING: read quickly for understanding.\n"
                            "COMPREHENSION: read passage, identify main idea, details, vocabulary and inference.\n"
                            "Answer in full sentences unless told otherwise.",
                            "Read for main idea, details and inference.",
                            [("What does comprehension test?", "Understanding of a passage")],
                        ),
                        _n(
                            "Vocabulary Building, Dictionary Skills, Skimming and Scanning",
                            "Vocabulary grows through reading; skimming and scanning are fast reading techniques.",
                            "Build vocabulary and use skimming/scanning effectively.",
                            "VOCABULARY: learn new words in context.\n"
                            "DICTIONARY: find word, pronunciation, meaning, example.\n"
                            "SKIMMING: read quickly for general idea.\n"
                            "SCANNING: look for specific information (dates, names, figures).\n"
                            "INTENSIVE READING: detailed study.\n"
                            "EXTENSIVE READING: wide reading for pleasure.",
                            "Skim for general idea; scan for specific details.",
                            [("Which technique finds a date in a text?", "Scanning"),
                             ("Which technique gives the general idea?", "Skimming")],
                        ),
                    ],
                },
                {
                    "title": "Writing",
                    "notes": [
                        _n(
                            "Handwriting, Punctuation and Paragraph Writing",
                            "Good writing uses clear handwriting, correct punctuation and organized paragraphs.",
                            "Write legibly, punctuate correctly and structure paragraphs.",
                            "HANDWRITING: legible, neat, consistent spacing.\n"
                            "PUNCTUATION: full stop (.), comma (,), question mark (?), exclamation (!), apostrophe (').\n"
                            "PARAGRAPH: topic sentence + supporting sentences + concluding sentence.\n"
                            "Example: 'Football is popular. It is played in schools. Many watch it. Therefore, it unites communities.'",
                            "Topic sentence states the main idea of a paragraph.",
                            [("What is a topic sentence?", "Sentence stating the main idea of a paragraph."),
                             ("How many ideas should a paragraph develop?", "One.")],
                        ),
                        _n(
                            "Descriptive and Narrative Composition",
                            "Descriptive writing paints a picture; narrative writing tells a story.",
                            "Write descriptive and narrative compositions.",
                            "DESCRIPTIVE: use senses (sight, sound, smell, touch, taste) and adjectives.\n"
                            "Example: 'The market was noisy, crowded and colourful.'\n"
                            "NARRATIVE: setting, characters, plot, conflict, climax, resolution.\n"
                            "Use past tense in narratives.",
                            "Describe with senses; narrate with plot.",
                            [("Which tense is used in narratives?", "Past tense")],
                        ),
                        _n(
                            "Informal and Formal Letters; Invitations, Diary and Note-Making",
                            "Different writing formats serve different purposes.",
                            "Write informal/formal letters, invitations, diary entries and notes.",
                            "INFORMAL LETTER: sender address, date, salutation (Dear John), body, closing (Yours sincerely/Your friend), name.\n"
                            "FORMAL LETTER: two addresses, date, salutation (Dear Sir/Madam), subject, body, closing (Yours faithfully), name.\n"
                            "INVITATION: event, date, time, venue, RSVP.\n"
                            "DIARY: date, personal reflection.\n"
                            "NOTE-MAKING: short points, headings, abbreviations.",
                            "Format differs by purpose and audience.",
                            [("Salutation in a formal letter to an unknown recipient?", "Dear Sir/Madam"),
                             ("Closing in a formal letter?", "Yours faithfully")],
                        ),
                    ],
                },
                {
                    "title": "Literature and Study Skills",
                    "notes": [
                        _n(
                            "Introduction to Literature and Oral Literature",
                            "Literature is creative writing; oral literature is passed by word of mouth.",
                            "Identify genres and features of oral literature.",
                            "GENRES: prose (novel, short story), poetry, drama.\n"
                            "ORAL LITERATURE: folktales, trickster stories, ogre stories, myths, legends, proverbs, riddles, songs.\n"
                            "Features: audience participation, repetition, gestures, tone.",
                            "Oral literature is performed; written literature is read.",
                            [("Name one genre of oral literature.", "Folktale / myth / proverb / riddle"),
                             ("What is a trickster story?", "A story where a clever character outwits others")],
                        ),
                        _n(
                            "Proverbs, Riddles, Poems and Introduction to Novels and Plays",
                            "Proverbs and riddles carry wisdom; poems and plays introduce literary analysis.",
                            "Interpret proverbs/riddles and appreciate poems, novels and plays.",
                            "PROVERB: 'Haraka haraka haina baraka' — haste has no blessing.\n"
                            "RIDDLE: 'What has legs but cannot walk?' → a table.\n"
                            "POEM: lines, stanzas, rhyme, rhythm, imagery.\n"
                            "NOVEL: long prose narrative; PLAY: drama with dialogue and stage directions.",
                            "Literature uses figurative and structural features.",
                            [("Give the meaning of 'Look before you leap'.", "Think before acting."),
                             ("What is a stanza?", "A group of lines in a poem")],
                        ),
                    ],
                },
            ],
        },
        # ================================================================
        # FORM 2
        # ================================================================
        {
            "title": "Form 2 - Listening, Grammar, Reading, Writing and Literature",
            "subtopics": [
                {
                    "title": "Listening and Speaking",
                    "notes": [
                        _n(
                            "Problematic Sounds, Stress, Intonation, Rhyme and Word Play",
                            "Advanced pronunciation includes stress, intonation and word play.",
                            "Use correct stress, intonation and recognize rhyme and puns.",
                            "STRESS: emphasis on a syllable (com-PU-ter).\n"
                            "INTONATION: rising for questions (Are you coming?), falling for statements.\n"
                            "RHYME: words with same ending sound (cat/hat).\n"
                            "PUN: word play with double meaning.\n"
                            "Problematic sounds: /θ/, /ð/, /ʃ/, /tʃ/.",
                            "Stress and intonation change meaning; puns play on double meaning.",
                            [("Rising intonation is used for?", "Questions"),
                             ("What is a pun?", "A play on words with double meaning")],
                        ),
                        _n(
                            "Listening Comprehension, Note-Taking, Interviews, Telephone Etiquette and Non-Verbal Cues",
                            "Listening skills support note-taking, interviews and communication.",
                            "Take notes, conduct interviews and use appropriate etiquette.",
                            "NOTE-TAKING: listen for key points, use abbreviations, headings.\n"
                            "INTERVIEW: prepare questions, listen actively, record answers.\n"
                            "TELEPHONE ETIQUETTE: greet, identify yourself, speak clearly, end politely.\n"
                            "NON-VERBAL: facial expressions, gestures, eye contact, posture.",
                            "Active listening and etiquette improve communication.",
                            [("Name one telephone etiquette rule.", "Identify yourself / speak clearly"),
                             ("What is active listening?", "Listening with full attention and response")],
                        ),
                    ],
                },
                {
                    "title": "Grammar",
                    "notes": [
                        _n(
                            "Collective and Compound Nouns; Possessives; Phrasal Quantifiers",
                            "Nouns can be collective, compound or possessive; quantifiers show amount.",
                            "Use collective/compound nouns, possessives and quantifiers correctly.",
                            "COLLECTIVE: team, flock, crowd.\n"
                            "COMPOUND: classroom, toothpaste, mother-in-law.\n"
                            "POSSESSIVE: John's book; the children's toys; its (no apostrophe for 'it is').\n"
                            "QUANTIFIERS: a piece of, a loaf of, a bunch of.",
                            "Possessives show ownership; quantifiers measure uncountables.",
                            [("Plural possessive of 'child'?", "children's"),
                             ("Give a quantifier for paper.", "a sheet of paper")],
                        ),
                        _n(
                            "Pronouns: Number and Person; Indefinite Pronouns",
                            "Pronouns agree in number and person; indefinite pronouns refer to non-specific people/things.",
                            "Use pronouns correctly in person and number.",
                            "PERSON: first (I/we), second (you), third (he/she/it/they).\n"
                            "NUMBER: singular/plural agreement.\n"
                            "INDEFINITE: someone, anybody, everyone, nothing, each.\n"
                            "Example: Everyone has finished (singular verb).",
                            "Indefinite pronouns take singular verbs.",
                            [("Choose: 'Everybody (has/have) arrived.'", "has")],
                        ),
                        _n(
                            "Auxiliary and Modal Verbs; Perfective and Progressive Aspects",
                            "Auxiliaries and modals show ability, possibility, obligation; aspects show completion/progress.",
                            "Use modals and aspects correctly.",
                            "MODALS: can, could, may, might, shall, should, will, would, must.\n"
                            "PERFECTIVE: has/have/had + past participle (She has eaten).\n"
                            "PROGRESSIVE: be + -ing (She is eating).\n"
                            "Perfect progressive: has been eating.",
                            "Modals show attitude; aspects show time/state of action.",
                            [("Identify the modal: 'You must go.'", "must"),
                             ("Which aspect is 'She has eaten'?", "Perfective")],
                        ),
                        _n(
                            "Adjectives, Adverbs, Prepositions, Conjunctions, Active/Passive Voice, Direct/Indirect Speech, Sentence Construction and Question Tags",
                            "These grammar areas build sentence variety and accuracy.",
                            "Use voice, speech, sentence patterns and question tags.",
                            "ACTIVE: The boy kicked the ball. PASSIVE: The ball was kicked by the boy.\n"
                            "DIRECT: He said, 'I am tired.' INDIRECT: He said that he was tired.\n"
                            "QUESTION TAG: You are coming, aren't you?\n"
                            "Sentence types: simple, compound, complex.",
                            "Passive focuses on action; indirect speech shifts tense.",
                            [("Passive of 'She wrote a letter.'", "A letter was written by her."),
                             ("Question tag for 'You can swim.'", "can't you?")],
                        ),
                    ],
                },
                {
                    "title": "Reading",
                    "notes": [
                        _n(
                            "Reading Comprehension, Intensive and Extensive Reading, Contextual Meaning, Library Skills",
                            "Reading skills build vocabulary and understanding.",
                            "Read intensively/extensively, infer meaning and use library resources.",
                            "CONTEXTUAL MEANING: word meaning from surrounding text.\n"
                            "INTENSIVE: detailed reading for study.\n"
                            "EXTENSIVE: wide reading for pleasure.\n"
                            "LIBRARY SKILLS: catalogue, borrowing, reference books, classification.",
                            "Use context for meaning; library organizes resources.",
                            [("What is contextual meaning?", "Meaning from surrounding words")],
                        ),
                        _n(
                            "Reading Novels, Plays and Poetry",
                            "Literary texts have structure, themes and devices.",
                            "Read and respond to novels, plays and poetry.",
                            "NOVEL: plot, characters, setting, themes, style.\n"
                            "PLAY: dialogue, stage directions, scenes, acts, conflict.\n"
                            "POETRY: speaker, tone, imagery, rhyme, rhythm, stanza, theme.",
                            "Each genre has its own features.",
                            [("What is a stage direction?", "Instruction in a play for actors"),
                             ("What is imagery?", "Descriptive language appealing to senses")],
                        ),
                    ],
                },
                {
                    "title": "Writing",
                    "notes": [
                        _n(
                            "Formal and Informal Letters; Invitations, Reports, Minutes and Speeches",
                            "Different formats serve different audiences and purposes.",
                            "Write formal/informal letters, invitations, reports, minutes and speeches.",
                            "FORMAL LETTER: two addresses, date, Dear Sir/Madam, subject, body, Yours faithfully, name.\n"
                            "INFORMAL: sender address, date, Dear Name, body, Yours sincerely, name.\n"
                            "REPORT: title, introduction, findings, recommendations, signature.\n"
                            "MINUTES: meeting details, attendance, agenda, decisions.\n"
                            "SPEECH: greeting, purpose, points, conclusion, thanks.",
                            "Match format to purpose and audience.",
                            [("Closing of a formal letter?", "Yours faithfully"),
                             ("What do minutes record?", "Decisions of a meeting")],
                        ),
                        _n(
                            "Dialogues, Descriptive, Narrative, Argumentative and Figurative Writing, Summary and Punctuation",
                            "Composition types and summary skills refine writing.",
                            "Write dialogues, compositions, summaries and punctuate correctly.",
                            "DIALOGUE: speaker labels, punctuation, natural speech.\n"
                            "DESCRIPTIVE: senses and adjectives.\n"
                            "NARRATIVE: plot, characters, conflict, resolution.\n"
                            "ARGUMENTATIVE: one side with evidence.\n"
                            "FIGURATIVE: simile, metaphor, personification.\n"
                            "SUMMARY: short, main points, own words, no examples.",
                            "Summary condenses main points in own words.",
                            [("What should a summary contain?", "Main points in own words"),
                             ("Give a simile example.", "As brave as a lion")],
                        ),
                    ],
                },
                {
                    "title": "Literature and Study Skills",
                    "notes": [
                        _n(
                            "Oral Narratives, Myths, Legends, Songs and Poetry Appreciation",
                            "Oral literature and poetry are performed and interpreted.",
                            "Analyze oral narratives, songs and poetry.",
                            "MYTH: explains origins/supernatural.\n"
                            "LEGEND: based on real events/people with exaggeration.\n"
                            "SONG: rhythm, repetition, call-and-response.\n"
                            "POETRY APPRECIATION: theme, tone, imagery, rhyme, rhythm, figures of speech.",
                            "Oral forms use performance features; poetry uses sound and imagery.",
                            [("What is a legend?", "A story based on real events with exaggeration")],
                        ),
                        _n(
                            "Themes and Characters, Plot Development, Studying a Novel and a Play",
                            "Literary study analyzes characters, themes and plot.",
                            "Analyze themes, characters and plot in novels and plays.",
                            "THEME: central idea (justice, love, betrayal).\n"
                            "CHARACTER: protagonist, antagonist, round/flat.\n"
                            "PLOT: exposition, rising action, climax, falling action, resolution.\n"
                            "Novel study: author, setting, characters, themes, style.",
                            "Analyze characters, themes and plot structure.",
                            [("Who is a protagonist?", "The main character"),
                             ("What is the climax?", "The turning point of the plot")],
                        ),
                    ],
                },
            ],
        },
        # ================================================================
        # FORM 3
        # ================================================================
        {
            "title": "Form 3 - Listening, Grammar, Reading, Writing and Literature",
            "subtopics": [
                {
                    "title": "Listening and Speaking",
                    "notes": [
                        _n(
                            "Advanced Pronunciation, Sentence Stress, Intonation, Oral Presentations, Complex Narratives and Debates",
                            "Advanced oral skills include presentations, debates and complex listening.",
                            "Present orally, debate and understand complex narratives.",
                            "SENTENCE STRESS: emphasize key words (I WANT to GO).\n"
                            "INTONATION: rising/falling for meaning.\n"
                            "PRESENTATION: structure (intro, body, conclusion), voice, eye contact, visuals.\n"
                            "DEBATE: motion, proposer, opposer, rebuttal, points of information.\n"
                            "COMPLEX NARRATIVE: multiple characters, flashbacks, themes.",
                            "Stress and intonation shape meaning; presentations need structure.",
                            [("What is sentence stress?", "Emphasis on key words in a sentence"),
                             ("Name one element of oral presentation.", "Eye contact / voice / structure")],
                        ),
                        _n(
                            "Interviews, Group Discussions and Public Speaking",
                            "Group discussions and interviews test communication skills.",
                            "Participate in interviews, discussions and public speaking.",
                            "INTERVIEW: prepare, listen, answer clearly, ask questions.\n"
                            "GROUP DISCUSSION: listen, contribute, respect others, summarize.\n"
                            "PUBLIC SPEAKING: confidence, clear voice, gestures, audience awareness.",
                            "Communication skills include listening, clarity and confidence.",
                            [("What is important in a group discussion?", "Listening and contributing respectfully")],
                        ),
                    ],
                },
                {
                    "title": "Grammar",
                    "notes": [
                        _n(
                            "Advanced Noun Classification, Pronoun Functions, Verb Phrases, Tenses and Aspects",
                            "Advanced grammar builds complex sentence control.",
                            "Classify nouns, use pronouns, verb phrases, tenses and aspects.",
                            "NOUN CLASSES: proper, common, abstract, collective, compound.\n"
                            "PRONOUN FUNCTIONS: subject, object, possessive, reflexive.\n"
                            "VERB PHRASES: main + auxiliary (has been reading).\n"
                            "TENSES: present, past, future; aspects: simple, progressive, perfective, perfect progressive.",
                            "Verb phrases combine auxiliaries and main verbs.",
                            [("Identify verb phrase: 'She has been reading.'", "has been reading")],
                        ),
                        _n(
                            "Conditionals, Active/Passive Voice, Reported Speech, Phrasal Verbs, Idioms, Clauses, Phrases and Sentence Types",
                            "Clauses and sentence types create complex meaning.",
                            "Use conditionals, voice, speech, clauses and sentence types.",
                            "CONDITIONALS: If it rains, we will stay (type 1); If it rained, we would stay (type 2); If it had rained, we would have stayed (type 3).\n"
                            "CLAUSES: main (independent) and subordinate (dependent).\n"
                            "PHRASES: noun, verb, adjective, adverb, prepositional.\n"
                            "SENTENCE TYPES: simple, compound, complex.\n"
                            "PHRASAL VERBS: give up, look after, put off.",
                            "Clauses make complex sentences; conditionals show possibility.",
                            [("What is a subordinate clause?", "A clause that depends on a main clause"),
                             ("Identify the conditional: 'If you study, you will pass.'", "Type 1")],
                        ),
                        _n(
                            "Sentence Transformation, Parallel Structures, Concord and Punctuation",
                            "Transformation and concord ensure accuracy and style.",
                            "Transform sentences, use parallel structures, observe concord and punctuate.",
                            "TRANSFORMATION: active↔passive, direct↔indirect, simple↔complex.\n"
                            "PARALLEL STRUCTURES: 'She likes reading, writing and drawing.'\n"
                            "CONCORD: subject-verb agreement (Each of the boys is here).\n"
                            "PUNCTUATION: colon, semicolon, dash, quotation marks.",
                            "Concord ensures agreement; parallel structure creates balance.",
                            [("Correct: 'Each of the boys (is/are) here.'", "is"),
                             ("What is parallel structure?", "Balanced grammatical forms in a sentence")],
                        ),
                    ],
                },
                {
                    "title": "Reading",
                    "notes": [
                        _n(
                            "Advanced Comprehension, Inference, Critical Reading and Vocabulary Development",
                            "Critical reading involves inference and evaluation.",
                            "Infer meaning, read critically and develop vocabulary.",
                            "INFERENCE: reading between the lines.\n"
                            "CRITICAL READING: evaluate argument, bias, tone, evidence.\n"
                            "VOCABULARY DEVELOPMENT: roots, prefixes, suffixes, synonyms, antonyms.",
                            "Inference uses clues; critical reading evaluates.",
                            [("What is inference?", "Drawing conclusions from clues in the text"),
                             ("What does critical reading evaluate?", "Argument, bias, evidence and tone")],
                        ),
                        _n(
                            "Intensive/Extensive Reading, Poetry Analysis, Literary Texts and Extract Analysis",
                            "Reading literary texts and extracts builds analytical skills.",
                            "Analyze poetry, literary texts and extracts.",
                            "INTENSIVE: detailed study of a text.\n"
                            "EXTENSIVE: wide reading.\n"
                            "POETRY ANALYSIS: theme, tone, imagery, rhyme, rhythm, figures of speech.\n"
                            "EXTRACT ANALYSIS: identify context, character, theme, style.",
                            "Extract questions test understanding of context and style.",
                            [("What is extract analysis?", "Study of a short passage from a text")],
                        ),
                    ],
                },
                {
                    "title": "Writing",
                    "notes": [
                        _n(
                            "Argumentative, Expository, Descriptive, Narrative and Discursive Essays",
                            "Essay types have different purposes and structures.",
                            "Plan and write different essay types.",
                            "ARGUMENTATIVE: one side with evidence.\n"
                            "EXPOSITORY: explain a topic.\n"
                            "DESCRIPTIVE: describe with senses.\n"
                            "NARRATIVE: tell a story.\n"
                            "DISCURSIVE: present both sides then give a stance.\n"
                            "Structure: introduction, body paragraphs, conclusion.",
                            "Match essay type to purpose and structure.",
                            [("What is a discursive essay?", "An essay presenting both sides of an issue"),
                             ("How many points per body paragraph?", "One main point")],
                        ),
                        _n(
                            "Speeches, Articles, Reports, Formal Correspondence, Summary, Note-Making, Editing and Proofreading",
                            "Functional writing applies to real-life formats.",
                            "Write functional texts and edit/proofread.",
                            "SPEECH: greeting, purpose, points, conclusion.\n"
                            "ARTICLE: headline, byline, body, conclusion.\n"
                            "REPORT: title, introduction, findings, recommendations.\n"
                            "FORMAL CORRESPONDENCE: formal letters, memos.\n"
                            "SUMMARY: main points in own words.\n"
                            "NOTE-MAKING: headings, abbreviations, short points.\n"
                            "EDITING: check grammar, spelling, punctuation, coherence.",
                            "Functional writing follows set formats; editing improves accuracy.",
                            [("What is proofreading?", "Checking for errors before finalizing"),
                             ("What does an article include?", "Headline, byline, body")],
                        ),
                    ],
                },
                {
                    "title": "Literature and Study Skills",
                    "notes": [
                        _n(
                            "Oral Literature Analysis, Character Analysis, Themes, Plot, Setting and Conflict",
                            "Literary analysis examines characters, themes and plot.",
                            "Analyze oral literature, characters, themes, plot and conflict.",
                            "ORAL LITERATURE ANALYSIS: genre, features, performance, audience.\n"
                            "CHARACTER: protagonist, antagonist, traits, development.\n"
                            "THEME: central idea.\n"
                            "PLOT: exposition, rising action, climax, falling action, resolution.\n"
                            "SETTING: time and place.\n"
                            "CONFLICT: man vs man, man vs nature, man vs self, man vs society.",
                            "Conflict drives plot; themes convey meaning.",
                            [("What is conflict in literature?", "Struggle between opposing forces")],
                        ),
                        _n(
                            "Literary Devices, Symbolism, Irony, Satire, Poetry, Drama, Novel Analysis and Short Stories",
                            "Literary devices enrich meaning and style.",
                            "Identify and analyze literary devices and genres.",
                            "DEVICES: simile, metaphor, personification, hyperbole, alliteration, onomatopoeia.\n"
                            "SYMBOLISM: object representing an idea.\n"
                            "IRONY: contrast between expectation and reality.\n"
                            "SATIRE: use of humour/ridicule to criticize.\n"
                            "GENRES: poetry (sound, imagery), drama (dialogue, stage), novel (plot, character), short story (brief narrative).",
                            "Devices create meaning beyond literal words.",
                            [("What is irony?", "Contrast between expectation and reality"),
                             ("Name one literary device.", "Simile / metaphor / personification")],
                        ),
                    ],
                },
            ],
        },
        # ================================================================
        # FORM 4
        # ================================================================
        {
            "title": "Form 4 - Listening, Grammar, Reading, Writing and Literature",
            "subtopics": [
                {
                    "title": "Listening and Speaking",
                    "notes": [
                        _n(
                            "Speech Preparation and Delivery, Debate Techniques, Interview Techniques and Public Speaking",
                            "Final-year oral skills focus on performance and technique.",
                            "Prepare and deliver speeches, debate and interview effectively.",
                            "SPEECH PREPARATION: choose topic, research, outline, practice.\n"
                            "DELIVERY: voice projection, pacing, gestures, eye contact, audience engagement.\n"
                            "DEBATE TECHNIQUES: clear stance, evidence, rebuttal, timing.\n"
                            "INTERVIEW TECHNIQUES: prepare, listen, answer confidently, ask questions.\n"
                            "PUBLIC SPEAKING: confidence, clarity, body language.",
                            "Preparation and practice improve oral performance.",
                            [("What is voice projection?", "Speaking loud and clearly to be heard")],
                        ),
                        _n(
                            "Advanced Listening Comprehension, Effective Communication and Pronunciation Revision",
                            "Listening and pronunciation are revised for exams.",
                            "Understand complex spoken texts and communicate effectively.",
                            "LISTENING: identify main idea, details, inference, speaker's attitude.\n"
                            "EFFECTIVE COMMUNICATION: clarity, audience awareness, feedback.\n"
                            "PRONUNCIATION REVISION: vowel/consonant sounds, stress, intonation.",
                            "Listen for meaning, attitude and inference.",
                            [("What is effective communication?", "Clear exchange of information with feedback")],
                        ),
                    ],
                },
                {
                    "title": "Grammar",
                    "notes": [
                        _n(
                            "Parts of Speech Revision, Advanced Sentence Construction and Analysis, Tenses and Aspects, Clauses and Phrases",
                            "Final grammar revision consolidates forms and sentence analysis.",
                            "Analyze sentences and use grammar accurately.",
                            "PARTS OF SPEECH: noun, pronoun, verb, adjective, adverb, preposition, conjunction, interjection.\n"
                            "SENTENCE ANALYSIS: subject, predicate, object, clause, phrase.\n"
                            "TENSES/ASPECTS: present, past, future; simple, progressive, perfective.\n"
                            "CLAUSES: main, subordinate; phrases: noun, verb, adjective, adverb, prepositional.",
                            "Analyze sentence structure for accuracy.",
                            [("Identify the subject in 'The tall boy ran fast.'", "The tall boy")],
                        ),
                        _n(
                            "Conditionals, Reported Speech, Passive Voice, Concord, Idioms, Proverbs, Phrasal Verbs, Sentence Transformation, Error Correction and Punctuation Revision",
                            "Grammar accuracy is tested through transformation and correction.",
                            "Apply grammar rules in transformation, correction and punctuation.",
                            "CONDITIONALS: types 1, 2, 3.\n"
                            "REPORTED SPEECH: tense shift, pronoun change.\n"
                            "PASSIVE: be + past participle.\n"
                            "CONCORD: subject-verb agreement.\n"
                            "IDIOMS: 'kick the bucket' (die).\n"
                            "PROVERBS: 'A stitch in time saves nine.'\n"
                            "PHRASAL VERBS: 'put off' (postpone).\n"
                            "TRANSFORMATION: change voice, speech or sentence type.\n"
                            "ERROR CORRECTION: identify and fix mistakes.\n"
                            "PUNCTUATION: comma, semicolon, colon, dash, quotation marks.",
                            "Transformation and correction test deep grammar control.",
                            [("Passive of 'They built a house.'", "A house was built."),
                             ("Correct: 'She don't like tea.'", "She doesn't like tea.")],
                        ),
                    ],
                },
                {
                    "title": "Reading",
                    "notes": [
                        _n(
                            "Advanced Comprehension, Critical Reading, Inference, Deduction, Vocabulary in Context, Summary and Précis, Analysis of Literary Extracts, Reading for Examinations",
                            "Final reading skills focus on critical analysis and exam technique.",
                            "Read critically, infer, summarize, analyze extracts and prepare for exams.",
                            "COMPREHENSION: main idea, details, inference, vocabulary.\n"
                            "CRITICAL READING: evaluate argument, bias, tone.\n"
                            "INFERENCE/DEDUCTION: conclusions from evidence.\n"
                            "VOCABULARY IN CONTEXT: meaning from surrounding words.\n"
                            "SUMMARY/PRÉCIS: concise main points.\n"
                            "EXTRACT ANALYSIS: context, character, theme, style.\n"
                            "EXAM READING: manage time, read questions first, answer precisely.",
                            "Read critically and answer precisely for exams.",
                            [("What is a précis?", "A concise summary of a passage"),
                             ("What should you do before reading a passage in an exam?", "Read the questions first")],
                        ),
                    ],
                },
                {
                    "title": "Writing",
                    "notes": [
                        _n(
                            "Imaginative, Discursive, Argumentative, Expository and Functional Writing",
                            "Final writing covers compositions and functional formats.",
                            "Write imaginative and functional texts for exams.",
                            "IMAGINATIVE: creative story/description.\n"
                            "DISCURSIVE: both sides then stance.\n"
                            "ARGUMENTATIVE: one side with evidence.\n"
                            "EXPOSITORY: explain a topic.\n"
                            "FUNCTIONAL: formal letters, reports, speeches, articles.\n"
                            "Structure: intro, body, conclusion; paragraphs develop one idea.",
                            "Match format and structure to purpose.",
                            [("What is functional writing?", "Writing for practical purposes like letters and reports")],
                        ),
                        _n(
                            "Formal Letters, Reports, Speeches, Articles, Summary Writing, Editing and Proofreading",
                            "Functional writing formats are tested in exams.",
                            "Produce accurate functional texts and edit work.",
                            "FORMAL LETTER: two addresses, date, salutation, subject, body, closing.\n"
                            "REPORT: title, introduction, findings, recommendations, signature.\n"
                            "SPEECH: greeting, purpose, points, conclusion, thanks.\n"
                            "ARTICLE: headline, byline, body.\n"
                            "SUMMARY: main points, own words.\n"
                            "EDITING: grammar, spelling, punctuation, coherence.",
                            "Formats and editing ensure accuracy.",
                            [("Closing of a formal letter?", "Yours faithfully"),
                             ("What does a report include?", "Introduction, findings, recommendations")],
                        ),
                    ],
                },
                {
                    "title": "Literature and Examination Preparation",
                    "notes": [
                        _n(
                            "Novel, Play, Short Story, Poetry and Oral Literature Revision",
                            "Final literature revision covers set texts and genres.",
                            "Revise set texts and analyze literary features.",
                            "NOVEL: plot, characters, themes, setting, style.\n"
                            "PLAY: dialogue, stage directions, conflict, themes.\n"
                            "SHORT STORY: plot, character, theme, brevity.\n"
                            "POETRY: theme, tone, imagery, rhyme, rhythm, devices.\n"
                            "ORAL LITERATURE: genres, features, performance.",
                            "Revise set texts by genre and features.",
                            [("What is a set text?", "A prescribed literary work for study")],
                        ),
                        _n(
                            "Character and Theme Analysis, Literary Techniques, Essay Writing Based on Set Texts and KCSE Examination Practice",
                            "Exam preparation includes analysis and essay writing.",
                            "Analyze characters/themes and write literature essays.",
                            "CHARACTER ANALYSIS: traits, role, development.\n"
                            "THEME ANALYSIS: central ideas and evidence.\n"
                            "LITERARY TECHNIQUES: devices, structure, style.\n"
                            "ESSAY WRITING: introduction, body (points + evidence), conclusion.\n"
                            "KCSE PRACTICE: past papers, timed essays, extract questions.",
                            "Support analysis with evidence from the text.",
                            [("What should a literature essay include?", "Introduction, points with evidence, conclusion")],
                        ),
                    ],
                },
            ],
        },
    ],
}