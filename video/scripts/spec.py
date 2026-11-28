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
("CLIP",V("133720"),6,18,1,False,None,[(6,11,"Tahniah untuk kerja baru you."),(11,14,"Harap you buat yang terbaik."),(14,18,"Jangan lupa cari kita orang kat sini.")]),
("CLIP",V("133720"),23,39,0.85,True,None,[(23,29,"Saya pernah buat salah besar..."),(29,33,"Tapi you tegur saya."),(33,37,"Bersyukur you tak buang saya."),(37,39,"You bagi saya peluang.")]),
("CLIP",V("133720"),96,106,1,False,None,[(96,98,"Saya harap kita tak putus hubungan."),(98,100,"Betul? Betul boleh datang ni?"),(100,106,"Saya harap kita tak putus hubungan.")]),
# Dilla
("CLIP",V("134854"),49,57,1,False,"Aunty Dilla",[(49,51,"Adilah ada script?"),(51,53,"Tak ada."),(53,57,"Saya nak say thank you to you lah.")]),
("CLIP",V("134854"),106,124,1,False,None,[(108,112,"Eh, dia nangis!"),(112,116,"Aduh, nak nangis..."),(118,122,"Kau tak boleh tengok Adila nangis kan?")]),
("CLIP",V("134854"),351,357,0.9,True,None,[(351,357,"You're the kindest one lah actually.")]),
("CLIP",V("134854"),369,381,0.9,True,None,[(369,373,"Today I serve the last."),(373,381,"Hope one day I can work with you again.")]),
# Yati
("CLIP",V("140459"),0,8,0.8,True,"Aunty Yati",[]),
("CLIP",V("140459"),212,220,1,False,None,[(212,216,"Habis tisu basah!"),(216,220,"Merepek!")]),
("CLIP",V("140459"),164,180,1,False,None,[(166,170,"Banyaklah awak ajar dia."),(174,180,"Terima kasih.")]),
("CLIP",V("140459"),352,364,0.85,True,None,[(352,355,"Thank you..."),(355,359,"dan minta maaf atas apa yang saya cakap."),(359,364,"Salah silap yang buat kita merajuk.")]),
# Siti
("CLIP",V("141314"),204,230,1,False,"Aunty Siti",[(204,206,"Tapi dah ada idea sekarang."),(206,208,"I nak resign, tapi dia tak kasi."),(213,217,"Sekarang dia pergi dulu!"),(217,221,"Patutnya dia tinggalkan aku sini?"),(225,230,"Dia suruh stay, tapi dia tak ada.")]),
("CLIP",V("141314"),305,325,0.9,True,None,[(305,307,"Tapi I wish you good luck."),(311,315,"I nampak you daripada manager..."),(319,321,"...jadi principal!"),(323,325,"I have faith for you.")]),
("CLIP",V("141314"),414,422,0.85,True,None,[(414,416,"Banyak sangat jasa sebenarnya."),(420,422,"Sebab 5 tahun lah.")]),
# middle hug
("CLIP",V("145457"),12,22.5,0.75,True,None,[]),
# Ira
("CLIP",V("142734"),51,74,1,False,"Aunty Ira",[(51,54,"Apa nak jadi dengan muka ni?"),(54,57,"Dah boleh start oi!"),(59,61,"Merah muka dia oi!"),(69,72,"Dia tak ready lah sebenarnya."),(72,74,"Cerita apa yang dalam hati je.")]),
("CLIP",V("142734"),108,116,1,False,None,[(108,111,"Terima kasih sebab banyak bersabar"),(111,116,"dengan perangai Ira dulu.")]),
("CLIP",V("142734"),194,210,0.9,True,None,[(194,197,"Tak sangka you keluar dulu daripada I."),(197,205,"I want to quit, I want to quit..."),(205,207,"But it didn't happen."),(207,210,"Hantar resignation letter pun tak jadi.")]),
("CLIP",V("142734"),257,266,1,False,None,[(257,260,"Semoga jumpa jodoh yang baik."),(260,262,"Amin."),(262,266,"Don't forget to visit!")]),
# Maz
("CLIP",V("144321"),18,26,0.8,True,"Aunty Maz",[]),
("CLIP",V("144321"),39,55,1,False,None,[(39,43,"Terima kasih kepada awak."),(45,49,"Awak banyak bimbing saya."),(51,55,"Saya rasa ikhlas awak ajar.")]),
("CLIP",V("144321"),138,152,0.9,True,None,[(138,140,"Saya sangat bersyukur."),(144,150,"Jarang nak jumpa yang betul-betul.")]),
("CLIP",V("144321"),240,258,0.85,True,None,[(240,246,"Saya minta maaf banyak-banyak."),(253,257,"Semoga Allah saja yang balas."),(257,258,"Amin.")]),
# Opah
("CLIP",V("143536"),24,40,1,False,"Opah",[(24,28,"Tempat baru, Aunty Ain..."),(32,34,"Opah dah nangis..."),(34,40,"Terima kasih ambil Opah kerja semula.")]),
("CLIP",V("143536"),46,54,0.8,True,None,[]),
("CLIP",V("143536"),116,132,0.85,True,None,[(116,120,"Opah minta maaf kalau ada salah."),(120,124,"Harap Aunty Ain maafkan Opah."),(124,130,"Opah anggap macam anak Opah sendiri.")]),
("CLIP",V("143536"),156,164,0.85,True,None,[(156,160,"Semoga Aunty Ain berjaya,"),(160,164,"di dunia dan akhirat. Opah doakan.")]),
("CLIP",V("143536"),172,179,0.8,True,None,[(173,175,"Opah makin sayu..."),(175,179,"makin pilu.")]),
# Diah
("CLIP",V("144821"),0,14.5,1,False,"Aunty Diah",[(0,2,"Saya cakap dengan Aunty Ain dulu ke?"),(2,8,"Aunty Ain last!"),(10,12,"Saya cakap dengan Ila dululah."),(12,14.5,"Saya cakap semua kan?")]),
# Anis
("CARD","c_anis.mp4"),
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
