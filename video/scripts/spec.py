# (source, start, end, speed, sad, name, [(s,e,text)])  times = source seconds
V=lambda x:"VID_20261127_%s.mp4"%x
SEQ=[
("CLIP",V("145457"),0,12,0.8,True,"Opah & Aunty Diah",[]),
("CARD","c_letter.mp4"),
("CARD","c_title.mp4"),
# Wani
("CLIP",V("132732"),0,9.5,1,False,"Aunty Wani",[(0,3,"Okay, saya cakaplah."),(3,5.5,"Saya tak tahu nak cakap apa ni."),(5.5,9.5,"Saya tak pandai cakap.")]),
("CLIP",V("132732"),29,37.5,0.85,True,None,[(29,33,"Walaupun Aunty Ain dekat je dengan kita,"),(33,37.5,"tapi dah tak boleh jumpa every day.")]),
("CLIP",V("132732"),38,45,1,False,None,[]),
("CLIP",V("132732"),59,72,1,False,None,[(59,64,"And I want to thank you,"),(64,66,"sebab ambil saya kerja kat sini."),(66,69,"Kalau tak, kita tak akan kenal."),(69,72,"Thank you lah.")]),
("CLIP",V("132732"),101,114,0.85,True,None,[(101,108,"Sorry kalau saya pernah buat awak sedih."),(108,112,"It's all about my attitude."),(112,114,"That's all.")]),
# Ila
("CLIP",V("133720"),2,6,1,False,"Aunty Ila",[(2,6,"Tak, tak, tak, tak!")]),
("CLIP",V("133720"),23,39,0.88,True,None,[(23,29,"Saya pernah buat salah besar..."),(29,33,"Tapi you tegur saya."),(33,37,"Bersyukur you tak buang saya."),(37,39,"You bagi saya peluang.")]),
("CLIP",V("133720"),39,64,1,False,None,[(39,48,"Kerja guru tadika ni impian saya juga."),(48,57,"You yang buat impian saya jadi kenyataan."),(57,59,"Alhamdulillah."),(59,64,"Terima kasih untuk segala-galanya.")]),
("CLIP",V("133720"),96,106,1,False,None,[(96,98,"Saya harap kita tak putus hubungan."),(98,100,"Betul? Betul boleh datang ni?"),(100,106,"Saya harap kita tak putus hubungan.")]),
# Dilla
("CLIP",V("134854"),106,124,1,False,"Aunty Dilla",[(108,112,"Eh, dia nangis!"),(112,116,"Aduh, nak nangis..."),(118,122,"Kau tak boleh tengok Adila nangis kan?")]),
("CLIP",V("134854"),262,274,1,False,None,[(264,271,"Saya dah kerja dengan ramai manager..."),(271,274,"Saya selalu dapat manager yang...")]),
("CLIP",V("134854"),348,381,0.9,True,None,[(350,354,"Awak lain daripada manager lain."),(354,356,"Saya suka dengan awak."),(356,360,"You're the best. The kindest one."),(360,362,"Terima kasih."),(367,373,"Tadi saya sedih lah..."),(373,379,"I hope one day I can work with you again.")]),
# Yati
("CLIP",V("140459"),0,8,0.8,True,"Aunty Yati",[]),
("CLIP",V("140459"),206,244,0.92,True,None,[(208,210,"Terima kasih..."),(210,214,"untuk Aunty Ain..."),(216,218,"Habis tisu basah!"),(218,220,"Merepek!"),(234,236,"Untuk Aunty Ain, terima kasih."),(236,240,"Anak saya dekat Bibi sini..."),(240,244,"Saya tak tahu nak cakap apa.")]),
("CLIP",V("140459"),339,343,1,False,None,[(339,343,"Tengoklah, dia pun nangis.")]),
("CLIP",V("140459"),352,372,0.85,True,None,[(355,357,"Terima kasih..."),(357,361,"dan minta maaf atas apa yang saya cakap."),(361,365,"Salah silap yang buat merajuk.")]),
# Siti
("CLIP",V("141314"),213,222,1,False,"Aunty Siti",[(213,217,"Sekarang dia pergi dulu!"),(217,221,"Patutnya dia tinggalkan aku sini?")]),
("CLIP",V("141314"),342,362,0.92,True,None,[(342,346,"Thank you very much untuk semua."),(348,352,"Dulu pasal transport..."),(352,358,"Aku banyak menyusahkan you juga."),(358,362,"Lima tahun tu lama lah.")]),
("CLIP",V("141314"),373,401,1,False,None,[(373,379,"Kalau manager lain, pergilah sendiri."),(379,386,"Kena naik Grab..."),(386,390,"...tak boleh claim pula."),(390,401,"Awak lebih memahami kita orang.")]),
("CLIP",V("141314"),408,437,0.9,True,None,[(410,416,"Banyak sangat jasa sebenarnya."),(419,421,"Banyak! Sebab lima tahun."),(428,432,"Tapi I wish you good luck."),(433,437,"Semoga you cepat...")]),
# middle hug
("CLIP",V("145457"),12,22.5,0.75,True,None,[]),
# Ira
("CLIP",V("142734"),54,62,1,False,"Aunty Ira",[(54,57,"Dah boleh start oi!"),(59,61,"Merah muka dia oi!")]),
("CLIP",V("142734"),130,142,0.92,True,None,[(130,132,"Masa saya sakit hati..."),(132,138,"Push me jadi the better version of myself.")]),
("CLIP",V("142734"),151,162,0.92,True,None,[(151,154,"Saya nangis, saya tak nak kerja dah."),(154,157,"Padahal masa tu baru masuk."),(157,162,"Awak pesan, benda ni boleh jadi kat sesiapa.")]),
("CLIP",V("142734"),183,215,0.95,True,None,[(183,190,"Tak sangka you pergi dulu daripada I."),(194,198,"Keluar dari sini dulu daripada I."),(198,205,"Dari awal, I nak berhenti, nak berhenti..."),(205,210,"Hantar surat resign pun tak jadi."),(210,215,"So I banyak terhutang budi dengan awak.")]),
("CLIP",V("142734"),226,238,0.95,True,None,[(226,230,"Good luck dekat tempat baru."),(230,238,"Gembira awak dapat kembangkan karier.")]),
# Maz
("CLIP",V("144321"),18,26,0.8,True,"Aunty Maz",[]),
("CLIP",V("144321"),55,78,0.95,True,None,[(55,62,"Sepanjang kerja dengan orang lain,"),(62,70,"tak pernah ada pengalaman yang baik."),(71,78,"Ini kali pertama.")]),
("CLIP",V("144321"),88,107,1,False,None,[(88,95,"I'm still in contact with you lah,"),(95,100,"sebab I still need your advice."),(100,107,"Dengan you, I can just say everything.")]),
("CLIP",V("144321"),196,222,0.95,True,None,[(196,202,"I really appreciate whatever you teach."),(202,209,"It helped me grow, jadi saya hari ini."),(209,217,"Banyak jasa you nak bentuk saya."),(218,222,"Hope I can continue the good things here.")]),
("CLIP",V("144321"),240,258,0.85,True,None,[(240,246,"Saya minta maaf banyak-banyak."),(253,257,"Semoga Allah saja yang balas."),(257,258,"Amin.")]),
# Opah
("CLIP",V("143536"),24,40,1,False,"Opah",[(24,28,"Tempat baru, Aunty Ain..."),(32,34,"Opah dah nangis..."),(34,40,"Terima kasih ambil Opah kerja semula.")]),
("CLIP",V("143536"),46,54,0.8,True,None,[]),
("CLIP",V("143536"),116,132,0.85,True,None,[(116,120,"Opah minta maaf kalau ada salah."),(120,124,"Harap Aunty Ain maafkan Opah."),(124,130,"Opah anggap macam anak Opah sendiri.")]),
("CLIP",V("143536"),156,164,0.85,True,None,[(156,160,"Semoga Aunty Ain berjaya,"),(160,164,"di dunia dan akhirat. Opah doakan.")]),
("CLIP",V("143536"),172,179,0.8,True,None,[(173,175,"Opah makin sayu..."),(175,179,"makin pilu.")]),
# Diah
("CLIP",V("144821"),0,9.5,1,False,"Aunty Diah",[(0,2,"Saya cakap dengan Aunty Ain dulu ke?"),(2,8,"Aunty Ain last!")]),
("CLIP","../raw2/diah.mp4",57,69,0.95,True,None,[(57,63,"Tak senang jumpa orang macam awak."),(63,69,"Tak kerja sama-sama buat saya sedih.")]),
("CLIP","../raw2/diah.mp4",69,87,0.95,True,None,[(69,76,"Bila dapat tahu, of course it's great news."),(76,82,"Tapi sebenarnya, saya sedih."),(82,85,"Saya fikir, kenapa?"),(85,87,"Kenapa tinggalkan saya?")]),
("CLIP","../raw2/diah.mp4",111,134,0.95,True,None,[(111,118,"Bila dapat tahu awak jadi principal,"),(118,122,"saya lagi rasa happy."),(122,127,"Saya betul-betul gembira untuk awak."),(127,132,"Selamat untuk awak dan anak-anak awak."),(132,134,"Saya sayang sangat-sangat.")]),
("CLIP","../raw2/diah.mp4",134,142,0.9,True,None,[(134,142,"Saya minta maaf...")]),
("CLIP","../raw2/diah.mp4",156,170,0.95,True,None,[(156,162,"Masa sakit hati pun, you still cakap dengan saya."),(162,169,"Terima kasih sebab terima saya.")]),
("CLIP","../raw2/diah.mp4",171,193,0.95,True,None,[(171,175,"Tak sangka boleh masuk Brainy Bunch."),(175,182,"Mungkin awak fikir, it's just a job."),(182,188,"Tapi benda tu yang mengubah saya."),(188,191,"Stay sini hampir 5 tahun."),(191,193,"Terima kasih banyak.")]),
("CLIP","../raw2/diah.mp4",193,208,1,False,None,[(193,196,"Jaga diri dan berjaya."),(196,201,"Nanti kalau kahwin, jemput!"),(201,204,"Kita tetap berhubung."),(204,206,"Bye bye Ommi. Saya sayang awak."),(206,208,"Bye bye.")]),
# Anis
("AUDIO","anis.m4a",0.4,33.8,"anis.jpg","Aunty Anis",[(0.4,6,"Hai Aunty Ain, I just want to say thank you"),(6,11.4,"for being part of my working journey."),(11.4,15.4,"Yang not easy, yang asyik menangis nak balik,"),(15.4,19.4,"yang cepat give up."),(19.4,25.4,"Thank you sebab layan seketul Anis,"),(25.4,32.1,"yang kadang-kadang merajuk macam budak-budak."),(32.1,33.8,"Walaupun saya memang budak-budak.")]),
("AUDIO","anis.m4a",39.5,72.8,"anis.jpg",None,[(39.5,49.3,"Thank you buat my first working experience feel great."),(57.4,62.2,"Tak semua orang dapat rasa macam ni."),(62.2,66.0,"Tapi saya dapat."),(66.0,69.6,"Saya sayang nak tinggalkan orang-orang kat situ."),(69.6,72.8,"But, life must go on.")]),
("AUDIO","anis.m4a",111.7,141.8,"anis.jpg",None,[(111.7,115.1,"Bila dapat tahu awak jadi principal,"),(116.6,122.9,"tak ada lagi yang jadi ibu kepada saya kat situ."),(123.8,131.1,"Alhamdulillah, Opah ada. Opah replacement you,"),(132.9,135.1,"but not the same."),(136.8,141.8,"Thank you for everything. I love you.")]),
("AUDIO","anis.m4a",162.8,169.4,"anis.jpg",None,[(162.8,165.8,"Semoga cepat kahwin."),(165.8,168.2,"Semoga bertemu jodoh yang baik."),(168.2,169.4,"Amin.")]),
("AUDIO","anis.m4a",189,227.4,"anis.jpg",None,[(189,193.2,"Terima kasih buat semua orang senyum."),(193.2,199.1,"Terima kasih untuk orang yang rasa nak putus asa,"),(199.1,202.1,"cepat berputus asa macam saya."),(202.9,205.5,"Tapi saya tetap teruskan hidup,"),(206.3,213.8,"sebab awak banyak beri sokongan pada saya."),(215.5,220.4,"Sedih bila ingat masa saya betul-betul jatuh."),(220.4,223.2,"Awak ada dengan saya. Awak tolong saya."),(223.2,225.2,"Terima kasih, Aunty Ain."),(225.2,227.4,"Memang saya sayang awak.")]),
# Bloopers
("CARD","c_blooper.mp4"),
("CLIP",V("142252"),20,28,1,False,None,[(22,24,"Posisi sikit, nanti kata gemuk!"),(25,27,"Oh, kau nak cakap aku gemuk?")]),
("CLIP",V("141314"),237,252,1,False,None,[(239,241,"Ah, bencilah!"),(249,252,"Bencilah kamera depan-depan!")]),
("CLIP",V("135329"),33,41,1,False,None,[]),
("CLIP",V("145457"),23,29.0,1,False,None,[]),
# Ending
("CLIP",V("153550"),0,5.3,0.8,True,None,[]),
("PHOTO","IMG_20261127_154626.jpg",4.0),
("CARD","c_end.mp4"),
]
