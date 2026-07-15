#!/usr/bin/env python3
"""Generate all 500 FIA CBT MCQs and write part modules."""

from __future__ import annotations

import textwrap
from pathlib import Path

OUT = Path(__file__).parent


def q(question: str, a: str, b: str, c: str, d: str, ans: str) -> dict:
    return {"q": question, "a": a, "b": b, "c": c, "d": d, "ans": ans}


def part1_english() -> list[dict]:
    qs = []
    # Grammar - tenses
    grammar = [
        ("She _____ to school every day.", "go", "goes", "going", "gone", "b"),
        ("They _____ football yesterday.", "play", "plays", "played", "playing", "c"),
        ("I _____ my homework before dinner.", "finish", "finished", "have finished", "finishing", "c"),
        ("He _____ in Lahore since 2010.", "live", "lives", "has lived", "is living", "c"),
        ("We _____ a movie when the power went out.", "watch", "watched", "were watching", "have watched", "c"),
        ("By next year, she _____ her degree.", "completes", "will complete", "will have completed", "completed", "c"),
        ("The letter _____ by the clerk.", "writes", "wrote", "was written", "is writing", "c"),
        ("If it rains, we _____ at home.", "stay", "stayed", "will stay", "staying", "c"),
        ("He asked me where I _____.", "live", "lived", "living", "lives", "b"),
        ("Neither the teacher nor the students _____ present.", "was", "were", "is", "are", "b"),
        ("Each of the boys _____ given a prize.", "was", "were", "are", "have", "a"),
        ("The news _____ shocking.", "were", "was", "are", "have been", "b"),
        ("Mathematics _____ my favorite subject.", "are", "is", "were", "have", "b"),
        ("A number of students _____ absent.", "was", "were", "is", "has", "b"),
        ("The number of accidents _____ increasing.", "are", "is", "were", "have", "b"),
        ("He is senior _____ me.", "than", "to", "from", "with", "b"),
        ("She is good _____ mathematics.", "in", "at", "on", "with", "b"),
        ("I am fond _____ reading.", "in", "at", "of", "with", "c"),
        ("He died _____ cholera.", "by", "of", "from", "with", "b"),
        ("The book is _____ the table.", "in", "at", "on", "by", "c"),
        ("He arrived _____ the station.", "in", "at", "on", "to", "b"),
        ("She has been ill _____ Monday.", "for", "since", "from", "by", "b"),
        ("I have known him _____ ten years.", "since", "for", "from", "by", "b"),
        ("He is _____ honest man.", "a", "an", "the", "no article", "b"),
        ("_____ sun rises in the east.", "A", "An", "The", "No article", "c"),
        ("He is _____ M.A.", "a", "an", "the", "no article", "b"),
        ("She speaks _____ English fluently.", "a", "an", "the", "no article", "d"),
        ("Which sentence is correct?", "He don't like tea.", "He doesn't likes tea.", "He doesn't like tea.", "He not like tea.", "c"),
        ("Choose the correct sentence.", "She is more taller than him.", "She is taller than him.", "She is most taller than him.", "She is tall than him.", "b"),
        ("Identify the error: 'He have gone to Karachi.'", "He", "have", "gone", "to", "b"),
    ]
    for item in grammar:
        qs.append(q(f"Choose the correct option: {item[0]}", item[1], item[2], item[3], item[4], item[5]))

    synonyms = [
        ("ABUNDANT", "Scarce", "Plentiful", "Rare", "Limited", "b"),
        ("BENEvolent", "Cruel", "Kind", "Harsh", "Strict", "b"),
        ("CONCISE", "Lengthy", "Brief", "Detailed", "Wordy", "b"),
        ("DILIGENT", "Lazy", "Hardworking", "Careless", "Slow", "b"),
        ("EPHEMERAL", "Permanent", "Short-lived", "Eternal", "Lasting", "b"),
        ("FRUGAL", "Wasteful", "Thrifty", "Extravagant", "Lavish", "b"),
        ("GAUNT", "Plump", "Thin", "Healthy", "Strong", "b"),
        ("HAPHAZARD", "Organized", "Random", "Planned", "Systematic", "b"),
        ("IMMACULATE", "Dirty", "Spotless", "Stained", "Tarnished", "b"),
        ("JUBILANT", "Sad", "Joyful", "Angry", "Gloomy", "b"),
        ("LUCID", "Unclear", "Clear", "Confusing", "Vague", "b"),
        ("METICULOUS", "Careless", "Precise", "Sloppy", "Hasty", "b"),
        ("NOVICE", "Expert", "Beginner", "Master", "Veteran", "b"),
        ("OBSCURE", "Famous", "Unknown", "Clear", "Bright", "b"),
        ("PRUDENT", "Reckless", "Wise", "Foolish", "Careless", "b"),
        ("QUELL", "Incite", "Suppress", "Encourage", "Provoke", "b"),
        ("ROBUST", "Weak", "Strong", "Fragile", "Delicate", "b"),
        ("SUCCINCT", "Verbose", "Concise", "Lengthy", "Rambling", "b"),
        ("TEDIOUS", "Exciting", "Boring", "Interesting", "Lively", "b"),
        ("VIVID", "Dull", "Bright", "Faded", "Dim", "b"),
        ("ALLEVIATE", "Worsen", "Relieve", "Aggravate", "Intensify", "b"),
        ("AUDACIOUS", "Timid", "Bold", "Shy", "Cowardly", "b"),
        ("CANDID", "Dishonest", "Frank", "Deceptive", "Secretive", "b"),
        ("DEBILITATE", "Strengthen", "Weaken", "Energize", "Fortify", "b"),
        ("ELUCIDATE", "Confuse", "Clarify", "Obscure", "Complicate", "b"),
    ]
    for item in synonyms:
        qs.append(q(f"Choose the synonym of {item[0]}:", item[1], item[2], item[3], item[4], item[5]))

    antonyms = [
        ("ACCEPT", "Reject", "Receive", "Take", "Admit", "a"),
        ("BRAVERY", "Cowardice", "Courage", "Valor", "Heroism", "a"),
        ("CONCEAL", "Reveal", "Hide", "Cover", "Mask", "a"),
        ("DESCEND", "Ascend", "Fall", "Drop", "Sink", "a"),
        ("EXPAND", "Contract", "Grow", "Enlarge", "Extend", "a"),
        ("FAMINE", "Abundance", "Hunger", "Starvation", "Scarcity", "a"),
        ("GUILTY", "Innocent", "Ashamed", "Responsible", "Culpable", "a"),
        ("HASTY", "Deliberate", "Quick", "Rapid", "Swift", "a"),
        ("INCREASE", "Decrease", "Grow", "Rise", "Expand", "a"),
        ("JUNIOR", "Senior", "Young", "Subordinate", "Minor", "a"),
        ("KIND", "Cruel", "Gentle", "Nice", "Friendly", "a"),
        ("LIABILITY", "Asset", "Debt", "Obligation", "Burden", "a"),
        ("MATURE", "Immature", "Grown", "Adult", "Ripe", "a"),
        ("NATURAL", "Artificial", "Organic", "Real", "Genuine", "a"),
        ("OPTIMIST", "Pessimist", "Hopeful", "Positive", "Cheerful", "a"),
        ("PERMANENT", "Temporary", "Lasting", "Enduring", "Stable", "a"),
        ("QUESTION", "Answer", "Query", "Inquiry", "Doubt", "a"),
        ("RISE", "Fall", "Ascend", "Climb", "Soar", "a"),
        ("SUCCESS", "Failure", "Victory", "Achievement", "Triumph", "a"),
        ("TRANSPARENT", "Opaque", "Clear", "See-through", "Lucid", "a"),
        ("VICTORY", "Defeat", "Win", "Triumph", "Success", "a"),
        ("WAR", "Peace", "Battle", "Conflict", "Combat", "a"),
        ("YOUTH", "Old age", "Childhood", "Adolescence", "Teenage", "a"),
        ("ZENITH", "Nadir", "Peak", "Summit", "Top", "a"),
        ("ADVANCE", "Retreat", "Progress", "Move forward", "Proceed", "a"),
    ]
    for item in antonyms:
        qs.append(q(f"Choose the antonym of {item[0]}:", item[1], item[2], item[3], item[4], item[5]))

    # One-word substitution & idioms
    ows = [
        ("A person who eats too much is called:", "Glutton", "Misanthrope", "Philanthropist", "Optimist", "a"),
        ("A person who hates mankind:", "Philanthropist", "Misanthrope", "Optimist", "Altruist", "b"),
        ("One who loves mankind:", "Misanthrope", "Philanthropist", "Pessimist", "Cynic", "b"),
        ("A government by the people:", "Autocracy", "Democracy", "Monarchy", "Oligarchy", "b"),
        ("A government by a king:", "Democracy", "Monarchy", "Republic", "Anarchy", "b"),
        ("Study of birds:", "Ornithology", "Entomology", "Geology", "Botany", "a"),
        ("Study of insects:", "Ornithology", "Entomology", "Zoology", "Anatomy", "b"),
        ("Study of earthquakes:", "Seismology", "Geology", "Meteorology", "Astronomy", "a"),
        ("A place where birds are kept:", "Aquarium", "Apiary", "Aviary", "Zoo", "c"),
        ("A place where bees are kept:", "Aviary", "Apiary", "Nursery", "Apiary", "b"),
        ("To rise with the lark means:", "To get up early", "To sleep late", "To fly high", "To sing well", "a"),
        ("To call a spade a spade means:", "To speak frankly", "To dig", "To lie", "To hide truth", "a"),
        ("A bone of contention means:", "A cause of dispute", "A bone fracture", "A medical issue", "A strong bond", "a"),
        ("To burn the midnight oil means:", "To work late", "To waste oil", "To sleep early", "To light lamps", "a"),
        ("To cry wolf means:", "To give false alarm", "To hunt wolves", "To be sad", "To howl", "a"),
        ("A dark horse means:", "An unexpected winner", "A black horse", "A weak candidate", "A slow runner", "a"),
        ("To hit the nail on the head means:", "To be exactly right", "To hammer", "To miss the point", "To hurt someone", "a"),
        ("To make hay while the sun shines means:", "To seize opportunity", "To farm", "To wait", "To rest", "a"),
        ("To turn a deaf ear means:", "To ignore", "To listen carefully", "To hear well", "To be deaf", "a"),
        ("At a stone's throw means:", "Very near", "Very far", "Throwing stones", "Heavy weight", "a"),
        ("A man of letters means:", "A scholar/writer", "A postman", "An illiterate", "A soldier", "a"),
        ("To take after means:", "To resemble", "To follow", "To chase", "To leave", "a"),
        ("To look down upon means:", "To despise", "To admire", "To look below", "To respect", "a"),
        ("To break the ice means:", "To start conversation", "To freeze water", "To end friendship", "To be cold", "a"),
        ("To read between the lines means:", "To understand hidden meaning", "To read carefully", "To skip lines", "To write", "a"),
    ]
    for item in ows:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    # Spelling & vocabulary
    spell = [
        ("Choose the correct spelling:", "Accomodation", "Accommodation", "Acommodation", "Acomodation", "b"),
        ("Choose the correct spelling:", "Occurence", "Occurrence", "Ocurrence", "Occurrance", "b"),
        ("Choose the correct spelling:", "Embarass", "Embarrass", "Embarras", "Embaras", "b"),
        ("Choose the correct spelling:", "Maintainance", "Maintenance", "Maintenence", "Maintennance", "b"),
        ("Choose the correct spelling:", "Seperate", "Separate", "Seperete", "Separete", "b"),
        ("Choose the correct spelling:", "Definately", "Definitely", "Definitly", "Definetely", "b"),
        ("Choose the correct spelling:", "Recieve", "Receive", "Receeve", "Receve", "b"),
        ("Choose the correct spelling:", "Occassion", "Occasion", "Ocasion", "Occation", "b"),
        ("Choose the correct spelling:", "Neccessary", "Necessary", "Necesary", "Neccesary", "b"),
        ("Choose the correct spelling:", "Commitee", "Committee", "Comittee", "Commite", "b"),
        ("The meaning of 'Procrastinate' is:", "Delay", "Hurry", "Complete", "Start", "a"),
        ("The meaning of 'Eloquent' is:", "Fluent in speech", "Silent", "Rude", "Confused", "a"),
        ("The meaning of 'Ambiguous' is:", "Having double meaning", "Clear", "Simple", "Obvious", "a"),
        ("The meaning of 'Inevitable' is:", "Unavoidable", "Preventable", "Optional", "Rare", "a"),
        ("The meaning of 'Obsolete' is:", "Outdated", "Modern", "New", "Current", "a"),
        ("A 'Cynic' is someone who:", "Distrusts others' motives", "Trusts everyone", "Is optimistic", "Is naive", "a"),
        ("'Credulous' means:", "Too ready to believe", "Skeptical", "Wise", "Doubtful", "a"),
        ("'Gregarious' means:", "Sociable", "Shy", "Lonely", "Hostile", "a"),
        ("'Impetuous' means:", "Impulsive", "Calm", "Patient", "Careful", "a"),
        ("'Loquacious' means:", "Talkative", "Quiet", "Silent", "Reserved", "a"),
    ]
    for item in spell:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    # Fill in blanks & comprehension style
    fill = [
        ("He is _____ man of integrity.", "a", "an", "the", "no article", "a"),
        ("Honesty is _____ best policy.", "a", "an", "the", "no article", "a"),
        ("She is _____ European.", "a", "an", "the", "no article", "a"),
        ("_____ rich should help the poor.", "A", "An", "The", "No article", "c"),
        ("He speaks _____ Urdu and English.", "both", "either", "neither", "not only", "a"),
        ("Not only he but also his brothers _____ guilty.", "was", "were", "is", "has", "b"),
        ("The man _____ car was stolen reported to police.", "who", "whom", "whose", "which", "c"),
        ("This is the house _____ I was born.", "where", "which", "that", "who", "a"),
        ("I wish I _____ a bird.", "am", "was", "were", "be", "c"),
        ("He behaves as if he _____ a king.", "is", "was", "were", "be", "c"),
        ("I would rather _____ than steal.", "die", "to die", "dying", "died", "a"),
        ("He insisted _____ paying the bill.", "in", "on", "at", "for", "b"),
        ("She is allergic _____ dust.", "with", "to", "from", "of", "b"),
        ("He is indifferent _____ politics.", "to", "in", "at", "with", "a"),
        ("She is capable _____ doing this work.", "for", "of", "in", "to", "b"),
        ("He is devoid _____ common sense.", "from", "of", "in", "with", "b"),
        ("She is intent _____ succeeding.", "in", "on", "at", "for", "b"),
        ("He is liable _____ punishment.", "for", "to", "of", "with", "b"),
        ("She is proficient _____ English.", "in", "at", "on", "with", "a"),
        ("He is tantamount _____ betrayal.", "with", "to", "for", "of", "b"),
    ]
    for item in fill:
        qs.append(q(f"Fill in the blank: {item[0]}", item[1], item[2], item[3], item[4], item[5]))

    return qs[:100]


def part2_gk() -> list[dict]:
    qs = []
    geo = [
        ("What is the capital of Australia?", "Sydney", "Melbourne", "Canberra", "Perth", "c"),
        ("Which is the largest ocean?", "Atlantic", "Indian", "Pacific", "Arctic", "c"),
        ("Mount Everest is located in:", "India", "Nepal/China border", "Bhutan", "Pakistan", "b"),
        ("The Sahara Desert is in:", "Asia", "Africa", "Australia", "South America", "b"),
        ("Which river is the longest in the world?", "Amazon", "Nile", "Yangtze", "Mississippi", "b"),
        ("The Suez Canal connects:", "Atlantic and Pacific", "Mediterranean and Red Sea", "Black Sea and Caspian", "Indian and Atlantic", "b"),
        ("Which country has the most population?", "India", "China", "USA", "Indonesia", "a"),
        ("The currency of Japan is:", "Yuan", "Won", "Yen", "Ringgit", "c"),
        ("Brussels is the capital of:", "France", "Belgium", "Netherlands", "Germany", "b"),
        ("Which continent is the driest?", "Africa", "Asia", "Antarctica", "Australia", "c"),
        ("The Dead Sea is located between:", "Egypt and Sudan", "Jordan and Israel", "Turkey and Syria", "Iraq and Iran", "b"),
        ("Lake Baikal is in:", "Russia", "Canada", "USA", "China", "a"),
        ("The Amazon rainforest is mainly in:", "Brazil", "Peru", "Colombia", "Venezuela", "a"),
        ("Which strait separates UK from France?", "Bering", "Dover/English Channel", "Malacca", "Hormuz", "b"),
        ("The Ring of Fire is associated with:", "Earthquakes and volcanoes", "Oil reserves", "Deserts", "Rainforests", "a"),
        ("Which is the smallest country?", "Monaco", "Vatican City", "San Marino", "Liechtenstein", "b"),
        ("Helsinki is the capital of:", "Norway", "Sweden", "Finland", "Denmark", "c"),
        ("The Andes mountains are in:", "South America", "North America", "Europe", "Asia", "a"),
        ("Which sea has no coastline?", "Mediterranean", "Sargasso", "Red Sea", "Black Sea", "b"),
        ("The Tropic of Cancer passes through Pakistan?", "Yes", "No", "Only in winter", "Only in Sindh", "b"),
        ("K2 is also known as:", "Mount Godwin-Austen", "Nanga Parbat", "Broad Peak", "Gasherbrum", "a"),
        ("The largest lake in Pakistan is:", "Manchar Lake", "Keenjhar Lake", "Hanna Lake", "Saif ul Malook", "a"),
        ("Which Pakistani city is called the City of Gardens?", "Karachi", "Lahore", "Islamabad", "Peshawar", "b"),
        ("The Indus River originates from:", "Tibet/China", "India", "Afghanistan", "Nepal", "a"),
        ("Which pass connects Pakistan and Afghanistan?", "Khyber Pass", "Bolan Pass", "Lowari Pass", "Khunjerab Pass", "a"),
    ]
    for item in geo:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    history = [
        ("World War I ended in:", "1918", "1919", "1945", "1939", "a"),
        ("World War II ended in:", "1943", "1944", "1945", "1946", "c"),
        ("The French Revolution began in:", "1789", "1799", "1776", "1815", "a"),
        ("The Berlin Wall fell in:", "1987", "1989", "1991", "1993", "b"),
        ("The United Nations was founded in:", "1943", "1945", "1948", "1950", "b"),
        ("Who discovered America in 1492?", "Magellan", "Columbus", "Vasco da Gama", "Marco Polo", "b"),
        ("The Renaissance began in:", "France", "Italy", "England", "Germany", "b"),
        ("The Industrial Revolution started in:", "USA", "Germany", "England", "France", "c"),
        ("The Cold War was between:", "USA and USSR", "USA and China", "UK and France", "Germany and Russia", "a"),
        ("Nelson Mandela was president of:", "Kenya", "Nigeria", "South Africa", "Ghana", "c"),
        ("The Magna Carta was signed in:", "1066", "1215", "1492", "1776", "b"),
        ("The first man on the moon was:", "Buzz Aldrin", "Neil Armstrong", "Yuri Gagarin", "John Glenn", "b"),
        ("The Titanic sank in:", "1910", "1912", "1914", "1920", "b"),
        ("The Great Depression started in:", "1925", "1929", "1933", "1941", "b"),
        ("Pearl Harbor was attacked in:", "1939", "1940", "1941", "1942", "c"),
        ("The atomic bomb was dropped on Hiroshima in:", "1944", "1945", "1946", "1947", "b"),
        ("The Vietnam War ended in:", "1973", "1975", "1977", "1980", "b"),
        ("The Soviet Union dissolved in:", "1989", "1990", "1991", "1993", "c"),
        ("9/11 attacks occurred in:", "1999", "2000", "2001", "2002", "c"),
        ("The Arab Spring began around:", "2008", "2010", "2012", "2014", "b"),
        ("Brexit referendum was held in:", "2014", "2015", "2016", "2017", "c"),
        ("COVID-19 pandemic declared in:", "2018", "2019", "2020", "2021", "c"),
        ("The first Nobel Prizes awarded in:", "1895", "1901", "1910", "1920", "b"),
        ("The League of Nations was replaced by:", "NATO", "UN", "EU", "ASEAN", "b"),
        ("The Marshall Plan aided:", "Post-WWII Europe", "Japan", "Africa", "Latin America", "a"),
    ]
    for item in history:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    orgs = [
        ("UN headquarters is in:", "Geneva", "New York", "Paris", "London", "b"),
        ("WHO headquarters is in:", "New York", "Geneva", "Paris", "Rome", "b"),
        ("NATO headquarters is in:", "Paris", "Brussels", "London", "Berlin", "b"),
        ("OPEC headquarters is in:", "Riyadh", "Vienna", "Dubai", "Doha", "b"),
        ("IMF headquarters is in:", "London", "Washington D.C.", "New York", "Geneva", "b"),
        ("World Bank headquarters is in:", "New York", "Washington D.C.", "Geneva", "London", "b"),
        ("ASEAN headquarters is in:", "Bangkok", "Jakarta", "Singapore", "Kuala Lumpur", "b"),
        ("SAARC headquarters is in:", "New Delhi", "Kathmandu", "Islamabad", "Dhaka", "b"),
        ("OIC headquarters is in:", "Riyadh", "Jeddah", "Cairo", "Istanbul", "b"),
        ("EU headquarters is in:", "Paris", "Brussels", "Berlin", "Amsterdam", "b"),
        ("UNESCO headquarters is in:", "Geneva", "Paris", "London", "Rome", "b"),
        ("FAO headquarters is in:", "Rome", "Geneva", "Paris", "New York", "a"),
        ("ILO headquarters is in:", "Geneva", "Paris", "London", "New York", "a"),
        ("ICJ is located in:", "Geneva", "The Hague", "New York", "Brussels", "b"),
        ("Interpol headquarters is in:", "Paris", "Lyon", "London", "Brussels", "b"),
        ("WTO headquarters is in:", "Geneva", "Paris", "Brussels", "London", "a"),
        ("IAEA headquarters is in:", "Geneva", "Vienna", "Paris", "Bonn", "b"),
        ("Red Cross founded by:", "Florence Nightingale", "Henry Dunant", "Louis Pasteur", "Marie Curie", "b"),
        ("Commonwealth of Nations head is:", "UK Monarch", "UN Secretary", "US President", "EU President", "a"),
        ("G7 does NOT include:", "Russia", "Japan", "Germany", "Italy", "a"),
        ("BRICS originally stood for Brazil, Russia, India, China, and:", "South Africa", "Saudi Arabia", "Singapore", "Spain", "a"),
        ("SCO full form:", "Shanghai Cooperation Organisation", "South China Organisation", "Security Council Organisation", "Strategic Cooperation Organisation", "a"),
        ("UN has how many permanent Security Council members?", "4", "5", "6", "10", "b"),
        ("UN General Assembly meets in:", "September", "January", "June", "December", "a"),
        ("UN Day is celebrated on:", "24 October", "1 January", "26 June", "10 December", "a"),
    ]
    for item in orgs:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    misc = [
        ("Nobel Peace Prize is awarded in:", "Stockholm", "Oslo", "Geneva", "Copenhagen", "b"),
        ("Olympics are held every:", "2 years", "3 years", "4 years", "5 years", "c"),
        ("FIFA World Cup 2022 was held in:", "Russia", "Qatar", "Brazil", "UAE", "b"),
        ("Cricket World Cup 2023 was won by:", "India", "Australia", "England", "Pakistan", "b"),
        ("The human body has how many bones (adult)?", "186", "206", "226", "256", "b"),
        ("Largest organ of human body:", "Liver", "Skin", "Brain", "Heart", "b"),
        ("Speed of light is approximately:", "300,000 km/s", "150,000 km/s", "30,000 km/s", "3,000 km/s", "a"),
        ("Water boils at (sea level):", "90°C", "100°C", "110°C", "120°C", "b"),
        ("Diamond is made of:", "Silicon", "Carbon", "Iron", "Gold", "b"),
        ("The chemical symbol for gold is:", "Go", "Gd", "Au", "Ag", "c"),
        ("The chemical symbol for silver is:", "Si", "Ag", "Au", "Sr", "b"),
        ("Photosynthesis occurs in:", "Roots", "Chloroplasts", "Mitochondria", "Nucleus", "b"),
        ("DNA stands for:", "Deoxyribonucleic Acid", "Dinitrogen Acid", "Dynamic Nuclear Acid", "Dual Nucleic Acid", "a"),
        ("The powerhouse of the cell is:", "Nucleus", "Ribosome", "Mitochondria", "Golgi body", "c"),
        ("Human blood groups include:", "A, B, AB, O", "A, B, C, D", "X, Y, Z", "P, Q, R", "a"),
        ("The planet closest to the Sun is:", "Venus", "Mercury", "Mars", "Earth", "b"),
        ("The largest planet is:", "Saturn", "Jupiter", "Neptune", "Uranus", "b"),
        ("The Red Planet is:", "Venus", "Mars", "Jupiter", "Mercury", "b"),
        ("One light year measures:", "Time", "Distance", "Speed", "Weight", "b"),
        ("The study of stars is:", "Geology", "Astronomy", "Biology", "Meteorology", "b"),
        ("Penicillin was discovered by:", "Louis Pasteur", "Alexander Fleming", "Marie Curie", "Edward Jenner", "b"),
        ("Theory of relativity by:", "Newton", "Einstein", "Galileo", "Hawking", "b"),
        ("Gravity was explained by:", "Einstein", "Newton", "Tesla", "Edison", "b"),
        ("Electric bulb invented by:", "Tesla", "Edison", "Faraday", "Bell", "b"),
        ("Telephone invented by:", "Edison", "Bell", "Marconi", "Tesla", "b"),
    ]
    for item in misc:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    return qs[:100]


def part3_pakistan() -> list[dict]:
    qs = []
    history_pk = [
        ("Pakistan Resolution was passed in:", "1940", "1942", "1944", "1946", "a"),
        ("Pakistan Resolution was passed at:", "Karachi", "Lahore", "Delhi", "Dhaka", "b"),
        ("Pakistan became independent on:", "14 August 1947", "15 August 1947", "23 March 1940", "1 January 1947", "a"),
        ("First Governor-General of Pakistan:", "Liaquat Ali Khan", "Quaid-e-Azam", "Ghulam Muhammad", "Iskander Mirza", "b"),
        ("First Prime Minister of Pakistan:", "Quaid-e-Azam", "Liaquat Ali Khan", "Nurul Amin", "Bhutto", "b"),
        ("Objectives Resolution adopted in:", "1947", "1949", "1956", "1973", "b"),
        ("First Constitution of Pakistan adopted:", "1956", "1962", "1973", "1949", "a"),
        ("Current Constitution adopted in:", "1956", "1962", "1973", "1985", "c"),
        ("Pakistan became Islamic Republic in:", "1947", "1956", "1973", "1985", "b"),
        ("East Pakistan became Bangladesh in:", "1969", "1970", "1971", "1972", "c"),
        ("Simla Agreement signed in:", "1965", "1971", "1972", "1974", "c"),
        ("Kargil conflict occurred in:", "1997", "1998", "1999", "2001", "c"),
        ("First martial law in Pakistan:", "1958", "1969", "1977", "1999", "a"),
        ("Ayub Khan's era:", "1958-1969", "1969-1971", "1977-1988", "1999-2008", "a"),
        ("Zulfiqar Ali Bhutto executed in:", "1977", "1978", "1979", "1980", "c"),
        ("Zia-ul-Haq died in:", "1985", "1988", "1990", "1992", "b"),
        ("Benazir Bhutto first became PM in:", "1985", "1988", "1990", "1993", "b"),
        ("Nuclear tests conducted in:", "1996", "1998", "2000", "2002", "b"),
        ("18th Amendment passed in:", "2008", "2010", "2012", "2015", "b"),
        ("CPEC launched in:", "2013", "2015", "2017", "2019", "b"),
        ("Who is known as Poet of the East?", "Iqbal", "Faiz", "Ghalib", "Mir Taqi Mir", "a"),
        ("Allama Iqbal presented Two Nation Theory at:", "Allahabad 1930", "Lahore 1940", "Delhi 1947", "Karachi 1947", "a"),
        ("Founder of Pakistan is:", "Allama Iqbal", "Quaid-e-Azam", "Liaquat Ali", "Sir Syed", "b"),
        ("Sir Syed Ahmad Khan founded:", "Muslim League", "Aligarh Movement", "Khilafat Movement", "Congress", "b"),
        ("Khilafat Movement was led by:", "Jinnah and Iqbal", "Maulana Muhammad Ali and Shaukat Ali", "Liaquat and Bhutto", "Ayub and Zia", "b"),
    ]
    for item in history_pk:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    constitution = [
        ("Pakistan has how many provinces?", "3", "4", "5", "6", "b"),
        ("National Assembly seats (general):", "272", "342", "100", "104", "b"),
        ("Senate total members:", "100", "104", "342", "272", "b"),
        ("Supreme Court Chief Justice appointed by:", "Parliament", "President", "PM", "Army Chief", "b"),
        ("Minimum age to vote in Pakistan:", "16", "17", "18", "21", "c"),
        ("National language of Pakistan:", "Punjabi", "Urdu", "English", "Sindhi", "b"),
        ("National sport of Pakistan:", "Football", "Cricket", "Hockey", "Squash", "c"),
        ("National flower of Pakistan:", "Rose", "Jasmine", "Lotus", "Tulip", "b"),
        ("National tree of Pakistan:", "Deodar", "Cedar/Deodar", "Banyan", "Oak", "b"),
        ("National animal of Pakistan:", "Lion", "Markhor", "Tiger", "Leopard", "b"),
        ("National bird of Pakistan:", "Eagle", "Chukar Partridge", "Peacock", "Falcon", "b"),
        ("Pakistan Day is celebrated on:", "14 August", "23 March", "6 September", "11 September", "b"),
        ("Defence Day is celebrated on:", "14 August", "23 March", "6 September", "25 December", "c"),
        ("Independence Day is:", "14 August", "23 March", "6 September", "1 January", "a"),
        ("Iqbal Day is:", "9 November", "25 December", "14 August", "23 March", "a"),
        ("Quaid's birthday is:", "9 November", "25 December", "14 August", "6 September", "b"),
        ("Capital of Pakistan:", "Karachi", "Lahore", "Islamabad", "Rawalpindi", "c"),
        ("Largest province by area:", "Punjab", "Sindh", "Balochistan", "KP", "c"),
        ("Largest province by population:", "Punjab", "Sindh", "KP", "Balochistan", "a"),
        ("Gwadar is in province:", "Sindh", "Balochistan", "Punjab", "KP", "b"),
        ("FATA merged with KP in:", "2016", "2018", "2020", "2014", "b"),
        ("Gilgit-Baltistan status:", "Province", "Administrative territory", "Federal territory", "Autonomous region", "b"),
        ("AJK capital is:", "Muzaffarabad", "Mirpur", "Gilgit", "Skardu", "a"),
        ("Parliament of Pakistan is called:", "Majlis-e-Shoora", "National Council", "Supreme Assembly", "Federal Council", "a"),
        ("President term in Pakistan:", "4 years", "5 years", "6 years", "7 years", "b"),
    ]
    for item in constitution:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    geography_pk = [
        ("Pakistan borders how many countries?", "3", "4", "5", "6", "b"),
        ("Pakistan does NOT border:", "India", "China", "Iran", "Nepal", "d"),
        ("Highest peak in Pakistan:", "Nanga Parbat", "K2", "Rakaposhi", "Tirich Mir", "b"),
        ("Length of Pakistan coastline (approx):", "650 km", "1046 km", "1500 km", "500 km", "b"),
        ("Mangla Dam is on river:", "Indus", "Jhelum", "Chenab", "Ravi", "b"),
        ("Tarbela Dam is on river:", "Indus", "Jhelum", "Chenab", "Sutlej", "a"),
        ("Warsak Dam is near:", "Lahore", "Peshawar", "Quetta", "Karachi", "b"),
        ("Thar Desert is in:", "Punjab", "Sindh", "Balochistan", "KP", "b"),
        ("Khyber Pass connects:", "Pakistan-China", "Pakistan-Afghanistan", "Pakistan-Iran", "Pakistan-India", "b"),
        ("Khunjerab Pass connects:", "Pakistan-China", "Pakistan-Afghanistan", "Pakistan-Iran", "Pakistan-India", "a"),
        ("Wagah border is with:", "China", "India", "Afghanistan", "Iran", "b"),
        ("Chagai Hills are in:", "Sindh", "Balochistan", "Punjab", "KP", "b"),
        ("Kirthar Range is in:", "Punjab", "Sindh", "Balochistan", "GB", "b"),
        ("Hunza Valley is in:", "KP", "GB", "AJK", "Punjab", "b"),
        ("Attabad Lake formed in:", "2005", "2010", "2015", "2000", "b"),
        ("Earthquake 2005 epicenter:", "Karachi", "Muzaffarabad", "Quetta", "Lahore", "b"),
        ("Quetta is capital of:", "Sindh", "Balochistan", "KP", "Punjab", "b"),
        ("Lahore is in province:", "Sindh", "Punjab", "KP", "Balochistan", "b"),
        ("Karachi is in province:", "Punjab", "Sindh", "Balochistan", "KP", "b"),
        ("Peshawar is capital of:", "Punjab", "Sindh", "KP", "Balochistan", "c"),
        ("Mohenjo-daro is in:", "Punjab", "Sindh", "Balochistan", "KP", "b"),
        ("Taxila is in:", "Sindh", "Punjab", "KP", "Balochistan", "b"),
        ("Minar-e-Pakistan is in:", "Karachi", "Lahore", "Islamabad", "Peshawar", "b"),
        ("Faisal Mosque architect:", "Turkish Vedat Dalokay", "British architect", "American architect", "Chinese architect", "a"),
        ("Largest city of Pakistan:", "Lahore", "Karachi", "Islamabad", "Faisalabad", "b"),
    ]
    for item in geography_pk:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    current = [
        ("Current PM of Pakistan (2024-26):", "Imran Khan", "Shehbaz Sharif", "Nawaz Sharif", "Asif Zardari", "b"),
        ("President of Pakistan (2024-26):", "Arif Alvi", "Asif Ali Zardari", "Mamnoon Hussain", "Dr. Alvi", "b"),
        ("Army Chief (2023 onwards):", "Gen Bajwa", "Gen Asim Munir", "Gen Raheel", "Gen Kayani", "b"),
        ("State Bank of Pakistan governor (recent):", "Jameel Ahmad", "Reza Baqir", "Ishrat Hussain", "Shamshad Akhtar", "a"),
        ("Pakistan's GDP rank (approx, world):", "Top 20", "Top 25", "Top 45", "Top 60", "c"),
        ("Main export of Pakistan:", "Textiles", "Oil", "Electronics", "Cars", "a"),
        ("Pakistan joined SCO as full member:", "2015", "2017", "2019", "2021", "b"),
        ("Reko Diq is famous for:", "Coal", "Copper/Gold", "Oil", "Gas", "b"),
        ("Thar Coal reserves are in:", "Punjab", "Sindh", "Balochistan", "KP", "b"),
        ("Suki Kinari Hydropower is in:", "Punjab", "KP", "Sindh", "GB", "b"),
        ("Orange Line Metro is in:", "Karachi", "Lahore", "Islamabad", "Peshawar", "b"),
        ("Green Line Bus in:", "Lahore", "Karachi", "Islamabad", "Multan", "b"),
        ("Pakistan Stock Exchange main index:", "KSE-100", "SENSEX", "NIKKEI", "FTSE", "a"),
        ("PTA stands for:", "Pakistan Telecommunication Authority", "Pakistan Trade Authority", "Public Transport Authority", "Postal Telecom Agency", "a"),
        ("FBR stands for:", "Federal Board of Revenue", "Finance Bureau of Revenue", "Federal Banking Regulation", "Fiscal Board of Records", "a"),
        ("NADRA stands for:", "National Database Registration Authority", "National Digital Records Agency", "National Data and Registration Authority", "National Development Authority", "c"),
        ("FIA stands for:", "Federal Investigation Agency", "Federal Intelligence Agency", "Foreign Investigation Authority", "Federal Internal Affairs", "a"),
        ("FIA was established in:", "1975", "1985", "1995", "2005", "a"),
        ("FIA operates under:", "Ministry of Interior", "Ministry of Defence", "Ministry of Finance", "Ministry of Law", "a"),
        ("NAB stands for:", "National Accountability Bureau", "National Audit Bureau", "National Anti-corruption Board", "National Assets Bureau", "a"),
        ("SECP regulates:", "Securities/Companies", "Sports", "Education", "Health", "a"),
        ("Pakistan's largest port:", "Gwadar", "Karachi Port", "Port Qasim", "Ormara", "b"),
        ("Gwadar Port developed with:", "USA", "China", "Saudi Arabia", "UAE", "b"),
        ("Pakistan's climate type mostly:", "Tropical", "Arid to semi-arid", "Polar", "Mediterranean only", "b"),
        ("Population of Pakistan (approx 2024):", "180 million", "200 million", "240+ million", "300 million", "c"),
    ]
    for item in current:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    return qs[:100]


def part4_islamic_science() -> list[dict]:
    qs = []
    islam = [
        ("How many pillars of Islam?", "4", "5", "6", "7", "b"),
        ("First pillar of Islam:", "Salah", "Shahadah", "Zakat", "Hajj", "b"),
        ("Zakat is _____ pillar.", "2nd", "3rd", "4th", "5th", "b"),
        ("Hajj is performed in month:", "Ramadan", "Shawwal", "Dhul Hijjah", "Muharram", "c"),
        ("Ramadan is _____ month of Islamic calendar.", "1st", "7th", "9th", "12th", "c"),
        ("First month of Islamic calendar:", "Ramadan", "Muharram", "Rajab", "Shaban", "b"),
        ("Night of Power (Laylat al-Qadr) in:", "Ramadan", "Shawwal", "Rajab", "Muharram", "a"),
        ("Quran revealed over:", "10 years", "23 years", "30 years", "40 years", "b"),
        ("First revelation to Prophet (PBUH) at:", "Madinah", "Cave Hira, Makkah", "Taif", "Jerusalem", "b"),
        ("First Caliph:", "Umar (RA)", "Abu Bakr (RA)", "Usman (RA)", "Ali (RA)", "b"),
        ("Second Caliph:", "Abu Bakr", "Umar ibn Khattab", "Usman", "Ali", "b"),
        ("Third Caliph:", "Abu Bakr", "Umar", "Usman ibn Affan", "Ali", "c"),
        ("Fourth Caliph:", "Abu Bakr", "Umar", "Usman", "Ali ibn Abi Talib", "d"),
        ("Battle of Badr in:", "1 AH", "2 AH", "3 AH", "5 AH", "b"),
        ("Battle of Uhud in:", "2 AH", "3 AH", "5 AH", "8 AH", "b"),
        ("Treaty of Hudaibiya in:", "5 AH", "6 AH", "7 AH", "8 AH", "b"),
        ("Conquest of Makkah in:", "6 AH", "7 AH", "8 AH", "10 AH", "c"),
        ("Prophet (PBUH) migrated to Madinah in:", "620 CE", "622 CE", "624 CE", "630 CE", "b"),
        ("Hijrah marks start of:", "Islamic calendar", "Gregorian calendar", "Persian calendar", "Hindu calendar", "a"),
        ("Prophet (PBUH) born in:", "Makkah", "Madinah", "Taif", "Jerusalem", "a"),
        ("Year of Prophet's birth (approx):", "570 CE", "610 CE", "622 CE", "632 CE", "a"),
        ("Prophet (PBUH) passed away in:", "630 CE", "632 CE", "634 CE", "640 CE", "b"),
        ("Number of Surahs in Quran:", "114", "113", "120", "100", "a"),
        ("Longest Surah:", "Al-Baqarah", "Al-Imran", "An-Nisa", "Al-Maidah", "a"),
        ("Shortest Surah:", "Al-Kawthar", "Al-Ikhlas", "An-Nas", "Al-Falaq", "a"),
    ]
    for item in islam:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    islam2 = [
        ("Bismillah appears at start of how many Surahs?", "113", "114", "112", "110", "a"),
        ("Surah without Bismillah:", "Al-Tawbah", "Al-Fatiha", "Al-Ikhlas", "Al-Nas", "a"),
        ("Surah repeated twice in one Para:", "Al-Fatiha", "Al-Ikhlas", "Al-Mulk", "Yasin", "a"),
        ("Angel who brought revelations:", "Jibreel (Gabriel)", "Mikail", "Israfil", "Izrael", "a"),
        ("Angel of death:", "Jibreel", "Izrael", "Mikail", "Israfil", "b"),
        ("Holy book of Muslims:", "Torah", "Injeel", "Quran", "Zabur", "c"),
        ("Holy book given to Prophet Musa (AS):", "Injeel", "Torah", "Quran", "Zabur", "b"),
        ("Holy book given to Prophet Isa (AS):", "Torah", "Injeel", "Quran", "Zabur", "b"),
        ("Holy book given to Prophet Dawud (AS):", "Torah", "Injeel", "Quran", "Zabur", "d"),
        ("Kaaba is in:", "Madinah", "Makkah", "Jerusalem", "Taif", "b"),
        ("Qibla direction for Muslims:", "Madinah", "Kaaba Makkah", "Jerusalem", "Cairo", "b"),
        ("Masjid al-Nabawi is in:", "Makkah", "Madinah", "Jerusalem", "Cairo", "b"),
        ("Masjid al-Aqsa is in:", "Makkah", "Madinah", "Jerusalem", "Cairo", "c"),
        ("Hajj is obligatory:", "Once in lifetime if able", "Every year", "Every 5 years", "Optional", "a"),
        ("Umrah can be performed:", "Any time", "Only in Dhul Hijjah", "Only in Ramadan", "Never", "a"),
        ("Tawaf means:", "Circumambulation of Kaaba", "Running between Safa-Marwa", "Standing at Arafat", "Stoning pillars", "a"),
        ("Sa'i is between:", "Safa and Marwa", "Mina and Arafat", "Makkah and Madinah", "Mina and Muzdalifah", "a"),
        ("Eid ul-Fitr after:", "Ramadan", "Hajj", "Muharram", "Rajab", "a"),
        ("Eid ul-Adha during:", "Ramadan", "Dhul Hijjah", "Shawwal", "Rajab", "b"),
        ("Fasting in Ramadan is:", "Fard", "Sunnah", "Wajib only for elders", "Optional", "a"),
        ("Taraweeh prayed in:", "Ramadan", "Shawwal", "Dhul Hijjah", "Muharram", "a"),
        ("Zakat percentage on wealth (general):", "2%", "2.5%", "5%", "10%", "b"),
        ("Number of daily obligatory prayers:", "3", "4", "5", "6", "c"),
        ("Jumuah prayer on:", "Friday", "Saturday", "Sunday", "Monday", "a"),
        ("Tahajjud is:", "Night prayer", "Morning prayer", "Afternoon prayer", "Evening prayer", "a"),
    ]
    for item in islam2:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    science = [
        ("Human body normal temperature:", "98.6°F / 37°C", "100°F", "95°F", "104°F", "a"),
        ("Normal human pulse (resting):", "40-50 bpm", "60-100 bpm", "120-150 bpm", "150+ bpm", "b"),
        ("Blood carries oxygen via:", "Plasma", "Red blood cells", "White blood cells", "Platelets", "b"),
        ("Vaccines work by:", "Killing all bacteria", "Stimulating immunity", "Replacing blood", "Increasing temperature", "b"),
        ("Vitamin from sunlight:", "Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D", "d"),
        ("Deficiency of iron causes:", "Scurvy", "Anemia", "Rickets", "Beriberi", "b"),
        ("Scurvy is due to lack of:", "Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D", "c"),
        ("Sound cannot travel through:", "Air", "Water", "Vacuum", "Steel", "c"),
        ("Speed of sound in air (approx):", "343 m/s", "3000 m/s", "30 m/s", "1500 m/s", "a"),
        ("Unit of electric current:", "Volt", "Ampere", "Ohm", "Watt", "b"),
        ("Unit of resistance:", "Volt", "Ampere", "Ohm", "Joule", "c"),
        ("Unit of power:", "Volt", "Ampere", "Watt", "Ohm", "c"),
        ("Newton's first law relates to:", "Inertia", "F=ma", "Action-reaction", "Gravity", "a"),
        ("F = ma is:", "First law", "Second law", "Third law", "Law of gravitation", "b"),
        ("Every action has equal opposite reaction:", "First law", "Second law", "Third law", "Fourth law", "c"),
        ("Gravity on moon compared to Earth:", "Same", "About 1/6", "Twice", "Zero", "b"),
        ("Metal that is liquid at room temperature:", "Iron", "Mercury", "Gold", "Copper", "b"),
        ("Hardest natural substance:", "Gold", "Iron", "Diamond", "Platinum", "c"),
        ("Ozone layer protects from:", "UV radiation", "Rain", "Wind", "Earthquakes", "a"),
        ("Greenhouse effect caused mainly by:", "Oxygen", "CO2 and greenhouse gases", "Nitrogen", "Helium", "b"),
        ("pH of pure water:", "5", "6", "7", "8", "c"),
        ("Acids have pH:", "Above 7", "Below 7", "Exactly 7", "Exactly 14", "b"),
        ("Bases have pH:", "Below 7", "Above 7", "Exactly 7", "Zero", "b"),
        ("Chemical formula of water:", "H2O", "CO2", "O2", "NaCl", "a"),
        ("Chemical formula of table salt:", "NaCl", "H2O", "CO2", "CaCO3", "a"),
    ]
    for item in science:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    science2 = [
        ("Center of atom:", "Electron", "Nucleus", "Proton only", "Neutron only", "b"),
        ("Charge of electron:", "Positive", "Negative", "Neutral", "Variable", "b"),
        ("Isotopes have same:", "Mass number", "Atomic number", "Neutrons always", "Electrons always different", "b"),
        ("Process of water cycle evaporation leads to:", "Clouds/precipitation", "Earthquakes", "Volcanoes", "Tides", "a"),
        ("Earth rotates on axis in:", "24 hours", "365 days", "12 hours", "30 days", "a"),
        ("Earth revolves around Sun in:", "24 hours", "365 days", "30 days", "12 hours", "b"),
        ("Lunar eclipse occurs when:", "Moon blocks Sun", "Earth blocks Sun's light to Moon", "Sun blocks Moon", "Stars align", "b"),
        ("Solar eclipse occurs when:", "Moon blocks Sun from Earth", "Earth blocks Sun", "Clouds block Sun", "Moon blocks stars", "a"),
        ("Largest mammal:", "Elephant", "Blue whale", "Giraffe", "Hippo", "b"),
        ("Plant process making food:", "Respiration", "Photosynthesis", "Digestion", "Fermentation", "b"),
        ("Human digestive juice in stomach:", "Bile", "Hydrochloric acid", "Saliva only", "Insulin", "b"),
        ("Largest gland in human body:", "Thyroid", "Liver", "Pancreas", "Pituitary", "b"),
        ("Insulin produced by:", "Liver", "Pancreas", "Kidney", "Heart", "b"),
        ("Kidneys filter:", "Blood", "Air", "Food only", "Bones", "a"),
        ("Smallest bone in human body:", "Stapes (ear)", "Femur", "Humerus", "Tibia", "a"),
        ("Largest bone:", "Femur", "Stapes", "Radius", "Clavicle", "a"),
        ("Number of chambers in human heart:", "2", "3", "4", "5", "c"),
        ("Blood group universal donor (RBC):", "AB+", "O-", "A+", "B+", "b"),
        ("Blood group universal recipient:", "O-", "AB+", "A-", "B-", "b"),
        ("Malaria caused by:", "Bacteria", "Plasmodium parasite", "Virus", "Fungus", "b"),
        ("TB caused by:", "Virus", "Bacteria", "Fungus", "Protozoa", "b"),
        ("AIDS caused by:", "Bacteria", "HIV virus", "Fungus", "Parasite", "b"),
        ("COVID-19 caused by:", "Bacteria", "SARS-CoV-2 virus", "Fungus", "Parasite", "b"),
        ("Antibiotics effective against:", "Viruses", "Bacteria", "All diseases", "Cancer only", "b"),
        ("MRI uses:", "X-rays", "Magnetic fields and radio waves", "Ultrasound only", "Gamma rays only", "b"),
    ]
    for item in science2:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    return qs[:100]


def part5_computer_math_iq_fia() -> list[dict]:
    qs = []
    computer = [
        ("CPU stands for:", "Central Processing Unit", "Computer Personal Unit", "Central Program Utility", "Core Processing Unit", "a"),
        ("RAM stands for:", "Read Access Memory", "Random Access Memory", "Run Access Memory", "Rapid Access Module", "b"),
        ("ROM is:", "Read Only Memory", "Random Only Memory", "Run Output Memory", "Read Output Module", "a"),
        ("1 KB equals:", "1000 bytes", "1024 bytes", "512 bytes", "2048 bytes", "b"),
        ("1 MB equals:", "1000 KB", "1024 KB", "512 KB", "100 KB", "b"),
        ("1 GB equals:", "1000 MB", "1024 MB", "512 MB", "2048 MB", "b"),
        ("Binary digit is called:", "Byte", "Bit", "Nibble", "Word", "b"),
        ("8 bits make:", "1 byte", "1 bit", "1 KB", "1 nibble only", "a"),
        ("OS stands for:", "Operating System", "Output System", "Online Service", "Optical Storage", "a"),
        ("Example of OS:", "MS Word", "Windows/Linux", "Chrome", "Photoshop", "b"),
        ("URL stands for:", "Uniform Resource Locator", "Universal Reference Link", "Unified Resource Link", "Uniform Reference Locator", "a"),
        ("HTTP stands for:", "HyperText Transfer Protocol", "High Transfer Text Protocol", "Hyper Transfer Tool Protocol", "Host Text Transfer Protocol", "a"),
        ("WWW stands for:", "World Wide Web", "World Web Wide", "Wide World Web", "Web World Wide", "a"),
        ("LAN stands for:", "Local Area Network", "Large Area Network", "Linked Access Network", "Local Access Node", "a"),
        ("WAN stands for:", "Wide Area Network", "Web Area Network", "Wireless Access Network", "World Area Node", "a"),
        ("VPN stands for:", "Virtual Private Network", "Verified Public Network", "Virtual Public Node", "Visual Private Network", "a"),
        ("Phishing is:", "Online fraud to steal data", "Hardware failure", "Virus removal", "Data backup", "a"),
        ("Malware means:", "Malicious software", "Good software", "Hardware tool", "Network cable", "a"),
        ("Firewall is used for:", "Network security", "Printing", "Gaming only", "Storage only", "a"),
        ("Ctrl+C typically:", "Copy", "Cut", "Paste", "Close", "a"),
        ("Ctrl+V typically:", "Copy", "Cut", "Paste", "Undo", "c"),
        ("Ctrl+Z typically:", "Copy", "Undo", "Paste", "Save", "b"),
        ("Extension of Word document:", ".docx", ".xlsx", ".pptx", ".pdf", "a"),
        ("Extension of Excel:", ".xlsx", ".docx", ".pptx", ".txt", "a"),
        ("PDF stands for:", "Portable Document Format", "Personal Data File", "Public Document File", "Printed Data Format", "a"),
    ]
    for item in computer:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    math = [
        ("2 + 2 × 3 =", "12", "8", "10", "6", "b"),
        ("Square of 15:", "200", "225", "250", "175", "b"),
        ("√144 =", "10", "11", "12", "14", "c"),
        ("25% of 200:", "25", "50", "75", "100", "b"),
        ("3/4 as percentage:", "25%", "50%", "75%", "80%", "c"),
        ("Average of 10, 20, 30:", "15", "20", "25", "30", "b"),
        ("If x + 5 = 12, x =", "5", "6", "7", "8", "c"),
        ("Area of rectangle 5×8:", "13", "40", "35", "45", "b"),
        ("Perimeter of square side 6:", "12", "18", "24", "36", "c"),
        ("Next in series 2, 4, 8, 16:", "24", "32", "20", "18", "b"),
        ("Next in series 1, 4, 9, 16:", "20", "25", "24", "30", "b"),
        ("Ratio 2:3, total 25, larger part:", "10", "12", "15", "18", "c"),
        ("Profit 20% on cost 500:", "50", "100", "600", "550", "b"),
        ("Simple interest: P=1000, R=5%, T=2 years:", "50", "100", "150", "200", "b"),
        ("3² + 4² =", "7", "12", "25", "49", "c"),
        ("LCM of 4 and 6:", "12", "24", "8", "6", "a"),
        ("HCF of 12 and 18:", "3", "6", "9", "12", "b"),
        ("0.5 as fraction:", "1/5", "1/2", "1/4", "2/5", "b"),
        ("20% of 500:", "50", "100", "150", "200", "b"),
        ("Cube of 3:", "6", "9", "27", "81", "c"),
        ("If 3 workers finish in 6 days, 6 workers in:", "2 days", "3 days", "4 days", "12 days", "b"),
        ("Speed 60 km/h for 2 hours, distance:", "30 km", "60 km", "120 km", "90 km", "c"),
        ("Age ratio 3:5, sum 40, younger:", "12", "15", "18", "25", "b"),
        ("Compound: 1000 at 10% for 1 year:", "100", "1100", "1010", "1200", "b"),
        ("Angle in straight line:", "90°", "180°", "360°", "45°", "b"),
    ]
    for item in math:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    iq = [
        ("Book is to Reading as Fork is to:", "Drawing", "Eating", "Writing", "Cooking", "b"),
        ("Ocean is to Water as Desert is to:", "Sand", "Mountain", "Forest", "Rain", "a"),
        ("Doctor is to Hospital as Teacher is to:", "Office", "School", "Court", "Factory", "b"),
        ("Pen is to Write as Knife is to:", "Cut", "Draw", "Paint", "Measure", "a"),
        ("Bird is to Fly as Fish is to:", "Walk", "Swim", "Run", "Crawl", "b"),
        ("Find odd one: Dog, Cat, Lion, Table", "Dog", "Cat", "Lion", "Table", "d"),
        ("Find odd one: Apple, Mango, Potato, Banana", "Apple", "Mango", "Potato", "Banana", "c"),
        ("Find odd one: January, May, June, Sunday", "January", "May", "June", "Sunday", "d"),
        ("If CAT = 3120, DOG = ?", "4157", "4156", "4158", "4159", "a"),
        ("Complete: ACE, BDF, CEG, ?", "DFH", "DGH", "EFH", "DFI", "a"),
        ("Complete: 1, 1, 2, 3, 5, ?", "6", "7", "8", "9", "c"),
        ("If South-East becomes North, West becomes:", "South", "North-East", "South-West", "East", "c"),
        ("A is B's brother, B is C's father, A is C's:", "Father", "Uncle", "Brother", "Son", "b"),
        ("Pointing to a man, woman says his mother is my mother's only daughter. Man is woman's:", "Son", "Brother", "Father", "Uncle", "b"),
        ("5 years ago, age ratio 3:5. Now ratio 5:7. Sum now?", "40", "50", "60", "70", "b"),
        ("Mirror image of 'b' looks like:", "d", "p", "q", "b", "c"),
        ("Count triangles in simple square with diagonal:", "4", "6", "8", "2", "c"),
        ("If 2@3=8, 3@4=18, 4@5=?", "24", "28", "32", "30", "c"),
        ("Which number replaces ?: 3, 9, 27, ?", "54", "81", "72", "63", "b"),
        ("Analogy: Clock is to Time as Thermometer is to:", "Heat/Temperature", "Weight", "Speed", "Length", "a"),
        ("Rearrange letters 'RACE' to form a word:", "Care", "Cear", "Acre only", "None", "a"),
        ("If all roses are flowers and some flowers fade quickly:", "All roses fade quickly", "Some roses may fade quickly", "No roses fade", "All flowers are roses", "b"),
        ("Cube faces: opposite of top is bottom. If 1 opposite 6, 2 opposite 5, 3 opposite ?", "4", "5", "6", "1", "a"),
        ("Series Z, X, V, T, ?", "R", "S", "Q", "P", "a"),
        ("If PEN = 35, INK = 32, PINK = ?", "47", "48", "49", "50", "a"),
    ]
    for item in iq:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    fia = [
        ("FIA was created under:", "FIA Act 1974", "Police Act 1861", "NAB Ordinance", "PECA 2016", "a"),
        ("FIA investigates:", "Traffic violations", "Federal crimes", "Local theft only", "Civil disputes only", "b"),
        ("FIA Immigration Wing handles:", "Passport fraud/immigration crimes", "Tax collection", "Education policy", "Health services", "a"),
        ("FIA Anti-Human Trafficking deals with:", "Smuggling of persons", "Drug patents", "Copyright only", "Land disputes", "a"),
        ("PECA stands for:", "Prevention of Electronic Crimes Act", "Pakistan Electronic Communication Act", "Public Electronic Crime Act", "Prevention of Economic Crimes Act", "a"),
        ("PECA enacted in:", "2014", "2016", "2018", "2020", "b"),
        ("Cybercrime in Pakistan primarily handled by:", "FIA Cyber Crime Wing", "PTA only", "NADRA", "FBR", "a"),
        ("Interpol notice for arrest is:", "Red Notice", "Blue Notice", "Green Notice", "White Notice", "a"),
        ("Money laundering investigated in Pakistan by:", "FIA AML/CFT", "Only SBP", "Only FBR", "Only NAB", "a"),
        ("FATF stands for:", "Financial Action Task Force", "Federal Anti-Terror Force", "Financial Audit Task Force", "Foreign Affairs Trade Forum", "a"),
        ("Pakistan was on FATF grey list until:", "2020", "2022", "2024", "Still on list", "b"),
        ("NACTA deals with:", "Counter-terrorism coordination", "Tax reform", "Trade policy", "Education", "a"),
        ("NACTA stands for:", "National Counter Terrorism Authority", "National Crime and Terror Agency", "National Council Against Terror", "National Counter Terror Action", "a"),
        ("FIA can investigate offences under:", "Federal laws", "Only provincial laws", "Only civil cases", "Only military law", "a"),
        ("Passport office fraud falls under:", "FIA", "FBR", "SECP", "WAPDA", "a"),
        ("Human smuggling routes often via:", "Air/land borders illegally", "Only sea legally", "Postal mail only", "None", "a"),
        ("Anti-corruption at federal level also involves:", "NAB", "Only FIA", "Only Police", "Only Army", "a"),
        ("FIA reports to:", "Ministry of Interior", "Ministry of Foreign Affairs", "Supreme Court", "ECP", "a"),
        ("Border management agency with FIA role:", "Immigration at airports/borders", "Only Navy", "Only Rangers only always", "Only Customs only", "a"),
        ("Forgery of documents is:", "Criminal offence", "Civil only", "Not punishable", "Administrative only", "a"),
        ("Extradition cases may involve:", "FIA and Ministry of Interior", "Only PTA", "Only ECP", "Only FBR", "a"),
        ("FIA training academy is known as:", "FIA Academy", "Police College Sihala only", "NADRA Institute", "ISI School", "a"),
        ("Cyber harassment cases filed under:", "PECA / relevant laws", "Only PPC traffic section", "Only tax law", "No law", "a"),
        ("FIA role in CPEC security:", "Investigative support as needed", "No role ever", "Only construction", "Only finance only", "a"),
        ("Citizens report cybercrime to:", "FIA Cyber Crime Reporting", "Only PTA helpline only always", "Only bank", "Only court directly", "a"),
    ]
    for item in fia:
        qs.append(q(item[0], item[1], item[2], item[3], item[4], item[5]))

    return qs[:100]


PARTS = {
    "part1_english": part1_english,
    "part2_gk": part2_gk,
    "part3_pakistan": part3_pakistan,
    "part4_islamic_science": part4_islamic_science,
    "part5_computer_math_iq_fia": part5_computer_math_iq_fia,
}


def write_part_file(name: str, questions: list[dict]) -> None:
    lines = [f'"""{name.replace("_", " ").title()} - {len(questions)} MCQs."""\n', "QUESTIONS = [\n"]
    for qd in questions:
        lines.append("    {\n")
        for key in ("q", "a", "b", "c", "d", "ans"):
            val = qd[key].replace("\\", "\\\\").replace('"', '\\"')
            lines.append(f'        "{key}": "{val}",\n')
        lines.append("    },\n")
    lines.append("]\n")
    (OUT / f"{name}.py").write_text("".join(lines))


def main() -> None:
    total = 0
    for name, fn in PARTS.items():
        qs = fn()
        write_part_file(name, qs)
        total += len(qs)
        print(f"{name}: {len(qs)} questions")
    print(f"Total: {total}")


if __name__ == "__main__":
    main()
