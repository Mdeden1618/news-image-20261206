"""40 stories for Sunday 6 December 2026 — researched 6 Dec ~01:45-02:10 UTC,
plus a fresh-results sweep by the builder at ~02:20 UTC (see README for the
audit trail, including two corrections: #16 reframed, #40 replaced).

MAIN tuples: (n, region, field, label, headline, summary, chip, source, art)
ADD tuples:   (n, region, field, title, source, label, chip)
"""
MAIN = [
(1, "MIDDLE EAST", "Motorsport", "CONFIRMED",
 "F1 FINALE: HADJAR'S FIRST POLE, ANTONELLI ALREADY CHAMPION",
 "The 2026 season finale at Yas Marina, 58 laps from 13:00 UTC. Hadjar "
 "takes his first career pole, 1:23.956, and with Antonelli forms F1's "
 "youngest front row ever, averaging 21 years old.",
 "58 LAPS · ROUND 23 OF 23", "Formula 1", "f1"),
(2, "EUROPE", "War", "REPORTED",
 "UKRAINE HITS REDKINO CHEMICAL PLANT IN TVER",
 "Ukraine struck the Redkino Experimental Plant in Tver Oblast overnight "
 "with missiles and drones, first reported by the Kyiv Independent at "
 "00:41 UTC. The plant makes cruise-missile fuel plus diesel and jet-fuel "
 "additives. Monitoring channel Exilenova Plus reported at least 10 "
 "blasts around the site; the same plant was hit on 9 October.",
 "10+ BLASTS REPORTED", "Kyiv Independent", "missile"),
(3, "MIDDLE EAST", "Humanitarian", "REPORTED",
 "GAZA BRACES FOR NEW STORM AS 103,000 TENTS LIE RUINED",
 "Gaza braces for a new storm, TRT World reported at 01:00 UTC, after "
 "three storm waves since 7 November damaged or flooded 103,000 tents "
 "and affected 220,000 people. The third wave alone, Friday night to "
 "Saturday 09:00, damaged 11,130 more tents and hit 3,816 families at "
 "53 sites.",
 "103,000 TENTS DAMAGED", "TRT World", "tent"),
(4, "EUROPE", "Football", "CONFIRMED",
 "NORTH LONDON DERBY: SPURS HOST LEAGUE LEADERS ARSENAL",
 "Premier League Matchday 14 on Sunday: Everton vs Fulham 14:00 UTC, "
 "Newcastle vs Sunderland 14:00 UTC in the Tyne-Wear derby, and "
 "Tottenham vs Arsenal 16:30 UTC. Arsenal arrive top of the table "
 "(9-3-1) while Spurs sit 13th. The Tyne-Wear derby is back in the "
 "Premier League after Sunderland's promotion.",
 "3 GAMES · 16:30 UTC", "NBC Sports", "soccer"),
(5, "EUROPE", "Chess", "CONFIRMED",
 "GUKESH MUST WIN GAME 10 TO KEEP WORLD TITLE ALIVE",
 "Game 10 of the FIDE World Chess Championship is played Sunday 6 Dec "
 "at 14:00 UTC in Geneva. Defending champion D Gukesh, with white, must "
 "win: he trails challenger Javokhir Sindarov 5.5-3.5 with five games "
 "left of 14. First to 7.5 points takes the crown; a 7-7 tie goes to a "
 "tiebreak on 12 December.",
 "5.5-3.5 · SINDAROV LEADS", "Chess.com", "chess"),
(6, "EUROPE", "Snooker", "CONFIRMED",
 "50TH UK CHAMPIONSHIP FINAL: TRUMP VS WU YIZE",
 "The 50th UK Championship final is played Sunday at York Barbican, "
 "sessions 13:00 and 19:00 GMT, best of 19 frames. Judd Trump faces "
 "Wu Yize; both came through Saturday's semi-finals, Trump 6-4 over "
 "Chang Bingyu and Wu 6-4 over Zhang Anda. The winner takes £312,500 "
 "from a £1,502,500 prize pool.",
 "£312,500 · WINNER'S PRIZE", "Flashscore", "snooker"),
(7, "CARIBBEAN", "Golf", "CONFIRMED",
 "SCHEFFLER AND BURNS TIED AT -14 FOR HERO FINALE",
 "The Hero World Challenge final round is played Sunday at Albany, "
 "Bahamas. Scottie Scheffler and Sam Burns share the lead at -14 (202) "
 "after 54 holes; the final pair tee off at 12:30 ET (17:30 UTC). Tiger "
 "Woods plays solo at 10:46 ET on +9, last of 19 after Justin Thomas "
 "withdrew Friday with a back injury.",
 "-14 · TIED AFTER 54 HOLES", "Golfweek", "golf"),
(8, "N. AMERICA", "American football", "CONFIRMED",
 "NFL WEEK 14: 12 GAMES, SNF TEXANS AT STEELERS",
 "Twelve games on Sunday 6 Dec: seven at 13:00 ET, two at 16:05 ET, "
 "two at 16:25 ET, and Sunday Night Football at 20:20 ET, Houston at "
 "Pittsburgh. The San Francisco 49ers (12-1) and Buffalo Bills (12-1) "
 "lead the standings, followed by the Chicago Bears (11-2).",
 "12 GAMES TODAY", "NFL", "football"),
(9, "OCEANIA", "Climate", "OFFICIAL",
 "AUSTRALIA SWELTERS: MAREE 47°C, EXTREME FIRE DANGER",
 "The heatwave rolls on Sunday: Maree in the South Australia outback "
 "is forecast 47°C, Birdsville 45°C, Mildura 42°C. Extreme fire danger "
 "warnings cover Wimmera and Mallee in Victoria and districts across "
 "South Australia. The Bureau of Meteorology calls the El Niño 'very "
 "strong' and summer temperatures likely 'extraordinarily high'.",
 "47°C · MAREE PEAK", "Bureau of Meteorology", "heat"),
(10, "N. AMERICA", "Football", "CONFIRMED",
 "MLS SEMIS OPEN: NEW ENGLAND 1-1 COLUMBUS AT HALF-TIME",
 "The MLS conference semi-finals opened at 00:30 UTC: New England vs "
 "Columbus at Gillette Stadium, Jack Harrison scoring in the 8th "
 "minute, 1-1 at half-time. Three more semis follow Sunday: Charlotte "
 "vs FC Cincinnati, FC Dallas vs St. Louis City, Vancouver vs San Jose. "
 "Conference finals are 11-12 Dec; MLS Cup is Friday 18 Dec.",
 "1-1 AT HALF-TIME · 4 SEMIS", "MLS", "soccer"),
(11, "ASIA", "Judo", "OFFICIAL",
 "JUDO TOKYO DAY 2: SEVEN TITLES ON THE LINE",
 "Day two of the Tokyo Judo Grand Slam, Sunday at Tokyo Metropolitan "
 "Gymnasium: seven titles — men -60, -66, -73, -81 kg; women -70, -78, "
 "+78 kg. Prelims from 08:30 JST, finals 17:00 JST (08:00 UTC). Stars "
 "in action: Hifumi Abe, Kurena Ikeda chasing a third straight Tokyo "
 "title, and Mao Arai. 394 judoka from 67 nations entered.",
 "7 TITLES · DAY 2", "IJF", "judo"),
(12, "MIDDLE EAST", "Motorsport", "CONFIRMED",
 "F2 TITLE DECIDER: DUNNE LEADS TSOLOV BY 3 POINTS",
 "The Formula 2 feature race runs Sunday at 09:15 UTC at Yas Marina, "
 "33 laps, deciding the title. Alexander Dunne leads Nikola Tsolov by "
 "three points after Saturday's sprint (Dunne 6th, Tsolov 4th). Dunne "
 "starts third, Tsolov four places behind him. Câmara, third in the "
 "standings, does not race the final — he moves up to F1 with Haas.",
 "3 POINTS · TITLE DECIDER", "Formula 2", "f2"),
(13, "SE ASIA", "Motorsport", "CONFIRMED",
 "RALLYCROSS WORLD CUP FINAL: FIRST CHAMPION IN JAKARTA",
 "Day two of the first FIA Rallycross World Cup at Ancol, Jakarta, on "
 "Sunday: Q3 and Q4 in the morning, then eight-car semi-finals and the "
 "final, crowning the first champion. After day one, Johan "
 "Kristoffersson leads RX1 on 100 points, Kevin Hansen has 90 and "
 "Sébastien Loeb is fifth on 75. 28 drivers from 12 nations.",
 "28 DRIVERS · 12 NATIONS", "FIA", "rallycross"),
]
ADD = [
(14, "N. AMERICA", "Basketball", "NBA CUP QF: PISTONS LEAD CELTICS 59-51 AT HALF-TIME",
 "Sportradar", "CONFIRMED", "59-51 · HALF-TIME"),
(15, "N. AMERICA", "Basketball", "NBA SUNDAY: 7 GAMES — SUNS @ ROCKETS, LAKERS @ THUNDER",
 "Sportradar", "CONFIRMED", "17-5 · HOUSTON & LAKERS"),
(16, "N. AMERICA", "Ice hockey", "NHL: 12 GAMES SATURDAY NIGHT, 6 MORE SUNDAY",
 "Sportradar", "CONFIRMED", "12+6 · SUNDAY UTC SLATE"),
(17, "ASIA", "Esports", "PGL MAJOR SINGAPORE: LAST DAY OF STAGE 3",
 "HLTV", "CONFIRMED", "$500,000 · WINNER'S PRIZE"),
(18, "EUROPE", "Ski", "BIATHLON HOCHFILZEN: FIRST RELAYS OF SEASON",
 "Nordic Mag", "CONFIRMED", "2 RELAYS · 10:30 & 13:15 UTC"),
(19, "N. AMERICA", "Ski", "BEAVER CREEK GS: BRAATHEN CHASES 4TH WIN IN 5",
 "FIS", "CONFIRMED", "3 OF 4 · BRAATHEN WINS"),
(20, "AFRICA", "Rugby", "SVNS CAPE TOWN DAY 2: KNOCKOUTS BEGIN",
 "Sportradar", "REPORTED", "4 TEAMS · WOMEN'S SEMIS"),
(21, "EUROPE", "Football", "LA LIGA: ATHLETIC CLUB VS REAL MADRID",
 "LiveScore", "CONFIRMED", "36 PTS · REAL MADRID"),
(22, "EUROPE", "Football", "REVIERDERBY: SCHALKE VS DORTMUND RETURNS",
 "Football Ground Guide", "CONFIRMED", "SINCE MAR 2023"),
(23, "EUROPE", "Football", "SERIE A: JUVENTUS VS UDINESE, MILAN VS PARMA",
 "LiveScore", "CONFIRMED", "4 GAMES SUNDAY"),
(24, "EUROPE", "Football", "LIGUE 1: MARSEILLE VS NICE",
 "Football Ground Guide", "REPORTED", "19:45 UTC KICK-OFF"),
(25, "N. AMERICA", "Football", "LIGA MX SEMI: CRUZ AZUL VS TOLUCA, LEG 2",
 "Bolavip", "CONFIRMED", "2-1 · TOLUCA LEAD"),
(26, "OCEANIA", "Cricket", "SHEFFIELD SHIELD DAY 4: NSW LEAD WA BY 18",
 "Cricinfo", "CONFIRMED", "5-153 · LYON'S FIGURES"),
(27, "OCEANIA", "Football", "A-LEAGUE: PHOENIX HOST ADELAIDE, SYDNEY VS VICTORY",
 "A-League", "CONFIRMED", "10 VS 1 · POINTS"),
(28, "OCEANIA", "Basketball", "NBL SUNDAY: UNITED VS BULLETS, KINGS VS WILDCATS",
 "NBL", "CONFIRMED", "2 GAMES SUNDAY"),
(29, "EUROPE", "Rugby", "TOP 14: TOULON VS BORDEAUX-BÈGLES CLOSES ROUND 11",
 "Sky Sports", "CONFIRMED", "20:05 UTC KICK-OFF"),
(30, "EUROPE", "Rugby", "PREMIERSHIP: SALE VS EXETER",
 "Sky Sports", "CONFIRMED", "15:00 UTC KICK-OFF"),
(31, "N. AMERICA", "Ice hockey", "PWHL SUNDAY: 3 GAMES, INCL. TORONTO @ OTTAWA",
 "PWHL", "REPORTED", "3 GAMES SUNDAY"),
(32, "OCEANIA", "Basketball", "WNBL SUNDAY: FLYERS VS CAPITALS, VENOM VS JEWELS",
 "Austadiums", "REPORTED", "2 GAMES SUNDAY"),
(33, "OCEANIA", "Cricket", "AUSTRALIA'S 14TH TEST SQUAD MEMBER DUE SUNDAY",
 "cricket.com.au", "REPORTED", "474 · CLAYTON'S BAGGY GREEN"),
(34, "MIDDLE EAST", "Culture", "F1 FINALE CONCERT: THE CHAINSMOKERS & THE SCRIPT",
 "Dubai Fast Living", "CONFIRMED", "2 ACTS · CLOSING SHOW"),
(35, "EUROPE", "Football", "EREDIVISIE: AJAX VS UTRECHT",
 "Football Ground Guide", "REPORTED", "13:30 UTC KICK-OFF"),
(36, "EUROPE", "Football", "BUNDESLIGA: ELVERSBERG VS STUTTGART",
 "Football Ground Guide", "REPORTED", "16:30 UTC KICK-OFF"),
(37, "EUROPE", "Football", "LIGA PORTUGAL: ESTRELA VS GIL VICENTE",
 "Unique Scores", "REPORTED", "15:30 UTC KICK-OFF"),
(38, "EUROPE", "Football", "SÜPER LIG: BEŞIKTAŞ VS SAMSUNSPOR",
 "Football Ground Guide", "REPORTED", "13:00 UTC KICK-OFF"),
(39, "EUROPE", "Football", "LIGUE 1: RENNES VS BREST",
 "Football Ground Guide", "REPORTED", "16:15 UTC KICK-OFF"),
(40, "GLOBAL", "Space", "ASTEROID 2026 XH PASSES EARTH SUNDAY",
 "NASA JPL", "CONFIRMED", "2.9 MOON DIST · 13:29 UTC"),
]
NUMBERS = [("58", "LAPS OF THE ABU DHABI GRAND PRIX"),
           ("47°C", "AUSTRALIA'S PEAK HEAT AT MAREE"),
           ("103,000", "TENTS DAMAGED IN GAZA STORMS"),
           ("10", "BLASTS AT REDKINO CHEMICAL PLANT"),
           ("£312,500", "UK SNOOKER WINNER'S PRIZE"),
           ("$1,000,000", "HERO WORLD CHALLENGE WINNER"),
           ("3", "POINTS SPLIT F2 TITLE RIVALS")]
TIMELINE = [("00:30", "NBA CUP QF"), ("03:00", "LIGA MX SEMI"),
            ("06:00", "PGL MAJOR"), ("09:15", "F2 TITLE RACE"),
            ("10:30", "BIATHLON RELAY"), ("13:00", "F1 ABU DHABI"),
            ("14:00", "CHESS GAME 10"), ("16:30", "N. LONDON DERBY")]
REGIONS = [("EUROPE", 16), ("N. AMERICA", 8), ("OCEANIA", 6),
           ("MIDDLE EAST", 4), ("ASIA", 2), ("SE ASIA", 1),
           ("CARIBBEAN", 1), ("AFRICA", 1), ("GLOBAL", 1)]
