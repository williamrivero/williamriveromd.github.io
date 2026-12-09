# -*- coding: utf-8 -*-
"""TTP and other thrombotic microangiopathies: Patients & Families tab (EN / TL / CEB / KAP).

Each string tuple is (en, tl, ceb, kap). Translations are drafts for native-speaker review (TNOTE).
Facts come from Scully et al., NDT 2026 (gfag264) and the other sources in refs.json.
"""

HERO_TAG = ("Blood and Kidney Emergency", "Emergency sa Dugo at Bato", "Emergency sa Dugo ug Kidney", "Emergency king Dara at Bato")

HERO_H1 = ("TTP and Other Thrombotic Microangiopathies: <em>Tiny Clots, Big Emergency</em>",
           "TTP at Iba pang Thrombotic Microangiopathy: <em>Maliliit na Namuong Dugo, Malaking Emergency</em>",
           "TTP ug Uban pang Thrombotic Microangiopathy: <em>Gagmay nga Namuo nga Dugo, Dakong Emergency</em>",
           "TTP at Aliwa pang Thrombotic Microangiopathy: <em>Malati a Mekulung Dara, Maragul a Emergency</em>")

HERO_SUB = (
    "Bruises, deep tiredness, confusion or dark urine can mean tiny clots are blocking the smallest blood vessels. What TTP and its relatives are, why they happen, how they are treated in the hospital, and what to watch for after you go home.",
    "Ang pasa, matinding pagod, pagkalito o maitim na ihi ay maaaring senyales na may maliliit na namuong dugo na humaharang sa pinakamaliliit na ugat. Ano ang TTP at mga kahawig nito, bakit nangyayari, paano ginagamot sa ospital, at ano ang dapat bantayan pag-uwi.",
    "Ang pasa, grabe nga kakapoy, kalibog o itom nga ihi mahimong timailhan nga adunay gagmay nga namuo nga dugo nga nagbabag sa pinakagagmay nga ugat. Unsa ang TTP ug ang mga susama niini, nganong mahitabo, unsaon pagtambal sa ospital, ug unsay bantayan inig-uli.",
    "Ing pasa, sobrang kapagal, pamaglitu o maitim a ibi malyaring tanda a atin malati a mekulung dara a mamalang king pekamalating ugat. Nanu ing TTP ampo reng kauri na, nung obat mamalyari, makananu yang gamutan king ospital, at nanu ing bantayan kaibat mung muli.",
)

URGENT = {
    "h": ("Go to the emergency room today if:", "Pumunta agad sa emergency room ngayong araw kung:", "Adto dayon sa emergency room karong adlawa kung:", "Lakwan me agad ing emergency room ngeni nung:"),
    "p": ("you have new bruises or tiny red dots on the skin together with any of these: confusion, trouble speaking, weakness of one side, severe headache, chest pain, dark or very little urine, yellow eyes, or feeling extremely weak. Call an ambulance for a seizure, chest pain or fainting. If you had TTP before, say so at the triage desk.",
          "may bago kang pasa o maliliit na pulang tuldok sa balat kasabay ng alinman dito: pagkalito, hirap magsalita, panghihina ng isang bahagi ng katawan, matinding sakit ng ulo, sakit sa dibdib, maitim o kakaunting ihi, naninilaw na mata, o labis na panghihina. Tumawag ng ambulansya kung may kombulsyon, sakit sa dibdib o nahimatay. Kung nagka-TTP ka na dati, sabihin ito sa triage.",
          "adunay bag-ong pasa o gagmay nga pula nga tuldok sa panit uban sa bisan unsa niini: kalibog, lisod pagsulti, kaluya sa usa ka bahin sa lawas, grabe nga sakit sa ulo, sakit sa dughan, itom o gamay ra nga ihi, nagdalag nga mata, o grabe nga kaluya. Tawag og ambulansya kung adunay kombulsyon, sakit sa dughan o nakuyapan. Kung nagka-TTP ka na kaniadto, isulti kini sa triage.",
          "atin kang bayung pasa o malating mapulang tuldok king balat kayabe ning nanumang metung kareni: pamaglitu, mirap manyalita, pamanyupaya ning metung a pilatan ning katawan, sobrang sakit ning ulu, sakit king salu, maitim o didikit a ibi, mabiyas a mata, o sobrang lupaypay. Tawag kang ambulansya nung atin kang kombulsiyon, sakit king salu o minayan. Nung mekit kang TTP kanita, sabian me king triage."),
}

CALL = {
    "h": ("Call your doctor within the day if:", "Tawagan ang iyong doktor sa loob ng araw kung:", "Tawagi ang imong doktor sulod sa adlaw kung:", "Tawagan me ing doktor mu king lalam ning aldo nung:"),
    "p": ("you had TTP and notice new bruising, bleeding gums, unusual tiredness or a headache that will not go away, you think you may be pregnant, or you were told your ADAMTS13 level has dropped.",
          "nagka-TTP ka at may napansin kang bagong pasa, dumudugong gilagid, kakaibang pagod o sakit ng ulo na hindi nawawala, sa tingin mo ay buntis ka, o sinabihan kang bumaba ang iyong ADAMTS13.",
          "nagka-TTP ka ug adunay namatikdan nga bag-ong pasa, nagdugo nga lagos, lahi nga kakapoy o sakit sa ulo nga dili mawala, sa imong hunahuna nagmabdos ka, o giingnan ka nga mius-os ang imong ADAMTS13.",
          "mekit kang TTP at atin kang apansin a bayung pasa, manaltalang gilagid, kakaibang kapagal o sakit ning ulu a ali mawala, sa isip mu magdalang tau ka, o sinabi kanu a minaba ing ADAMTS13 mu."),
}

ONE_MINUTE = {
    "h": ("The one-minute answer", "Ang sagot sa isang minuto", "Ang tubag sa usa ka minuto", "Ing sagot king metung a minutu"),
    "items": [
        ("Thrombotic microangiopathy (TMA) means tiny clots inside the smallest blood vessels. They use up platelets, tear red blood cells and starve the brain, heart and kidneys of blood.",
         "Ang thrombotic microangiopathy (TMA) ay maliliit na namuong dugo sa loob ng pinakamaliliit na ugat. Inuubos nito ang platelets, pinupunit ang mga pulang selula ng dugo at nawawalan ng dugo ang utak, puso at bato.",
         "Ang thrombotic microangiopathy (TMA) nagpasabot og gagmay nga namuo nga dugo sulod sa pinakagagmay nga ugat. Gahurot kini sa platelets, gigisi ang mga pula nga selula sa dugo ug gikulangan og dugo ang utok, kasingkasing ug kidney.",
         "Ing thrombotic microangiopathy (TMA) malati a mekulung dara king lalam ning pekamalating ugat. Ubusan na ing platelets, pupunitan na ing mapulang selula ning dara at kulangan dara ing utak, pusu at bato."),
        ("TTP is the most urgent kind. A blood enzyme called ADAMTS13 that works like scissors is missing, usually because the immune system attacks it.",
         "Ang TTP ang pinakamadaliang uri. Nawawala ang isang enzyme sa dugo na tinatawag na ADAMTS13 na parang gunting, kadalasan dahil inaatake ito ng immune system.",
         "Ang TTP mao ang labing dinalian nga matang. Nawala ang usa ka enzyme sa dugo nga gitawag og ADAMTS13 nga murag gunting, kasagaran tungod kay giatake kini sa immune system.",
         "Ing TTP ing pekamadalian a uri. Mawala ing metung a enzyme king dara a aus dang ADAMTS13 a kasing gunting, kalupagan uling atakian ne ning immune system."),
        ("Treatment starts within hours: plasma exchange, steroids and other medicines. Platelet transfusion is usually avoided.",
         "Nagsisimula ang gamutan sa loob ng ilang oras: plasma exchange, steroid at iba pang gamot. Kadalasang iniiwasan ang pagsasalin ng platelets.",
         "Magsugod ang pagtambal sulod sa pipila ka oras: plasma exchange, steroid ug uban pang tambal. Kasagaran gilikayan ang pagsalin og platelets.",
         "Mumpisa ing gamutan king lalam ning pilan a oras: plasma exchange, steroid at aliwa pang gamut. Kalupagan iwasan ing pamanyalin platelets."),
        ("TTP can come back. Regular blood tests, even when you feel well, catch it early.",
         "Maaaring bumalik ang TTP. Ang regular na pagsusuri ng dugo, kahit maayos ang pakiramdam mo, ay nakahuhuli nito nang maaga.",
         "Mahimong mobalik ang TTP. Ang regular nga pagsusi sa dugo, bisan maayo ang imong pamati, makadakop niini og sayo.",
         "Malyaring mibalik ing TTP. Ing regular a pamanyusuri ning dara, agyang mayap ing pamakiramdam mu, ya ing makadakup kaniti a maaga."),
    ],
}

TNOTE = ("",
         "Paalala: draft pa ang salin na ito at hinihintay ang pagsusuri ng katutubong tagapagsalita. Ang Ingles na bersyon ang sinuri.",
         "Pahinumdom: draft pa kini nga hubad ug naghulat sa pagsusi sa lumad nga mamumulong. Ang Ingles nga bersyon ang nasusi.",
         "Paalala: draft pa ing salin a iti at manaya king pamanigaral ning katutubung manyalita. Ing Ingles a bersyun ing linawe.")

SECTIONS = [
 {"id": "p-what", "pill": "What It Is",
  "tag": ("The Basics", "Ang Pangunahing Kaalaman", "Ang Sukaranan", "Deng Pangunang Kabaluan"),
  "h2": ("What TTP and TMA are", "Ano ang TTP at TMA", "Unsa ang TTP ug TMA", "Nanu ing TTP at TMA"),
  "blocks": [
   ("intro", ("<strong>Thrombotic microangiopathy (TMA)</strong> is a group of illnesses in which tiny clots form inside the smallest blood vessels. \"Thrombotic\" means clot, \"micro\" means small, \"angiopathy\" means disease of the blood vessels. <strong>Thrombotic thrombocytopenic purpura (TTP)</strong> is the most urgent member of the group: without treatment, more than 9 out of 10 people die. With fast treatment, most survive.",
              "Ang <strong>thrombotic microangiopathy (TMA)</strong> ay grupo ng mga sakit kung saan may maliliit na namuong dugo sa loob ng pinakamaliliit na ugat. Ang \"thrombotic\" ay namuong dugo, ang \"micro\" ay maliit, ang \"angiopathy\" ay sakit ng mga ugat. Ang <strong>thrombotic thrombocytopenic purpura (TTP)</strong> ang pinakamadalian sa grupo: kung hindi gagamutin, mahigit 9 sa bawat 10 tao ang namamatay. Kapag mabilis ang gamutan, karamihan ay nabubuhay.",
              "Ang <strong>thrombotic microangiopathy (TMA)</strong> usa ka grupo sa mga sakit diin adunay gagmay nga namuo nga dugo sulod sa pinakagagmay nga ugat. Ang \"thrombotic\" nagpasabot og namuo nga dugo, ang \"micro\" gamay, ang \"angiopathy\" sakit sa mga ugat. Ang <strong>thrombotic thrombocytopenic purpura (TTP)</strong> ang labing dinalian sa grupo: kung dili matambalan, kapin sa 9 sa matag 10 ka tawo ang mamatay. Kung paspas ang pagtambal, kadaghanan mabuhi.",
              "Ing <strong>thrombotic microangiopathy (TMA)</strong> grupu da reng sakit nung nu atin malating mekulung dara king lalam ning pekamalating ugat. Ing \"thrombotic\" mekulung dara, ing \"micro\" malati, ing \"angiopathy\" sakit da reng ugat. Ing <strong>thrombotic thrombocytopenic purpura (TTP)</strong> ing pekamadalian king grupu: nung e gamutan, mabilug king 9 king balang 10 a tau ing mate. Nung masikan ing gamutan, ing kayaliwan mabie.")),
   ("p", ("The tiny clots do three things at once. They use up platelets, the cells that stop bleeding, so you bruise easily. They tear red blood cells as they squeeze past, so you become pale, tired and slightly yellow. And they block blood flow to organs, most dangerously the brain, heart and kidneys.",
          "Tatlong bagay ang sabay-sabay na ginagawa ng maliliit na namuong dugo. Inuubos nila ang platelets, ang mga selulang pumipigil sa pagdurugo, kaya madali kang magkapasa. Pinupunit nila ang mga pulang selula ng dugo habang dumadaan, kaya namumutla ka, napapagod at bahagyang naninilaw. At hinaharangan nila ang daloy ng dugo sa mga organ, lalo na ang utak, puso at bato.",
          "Tulo ka butang ang dungan nga buhaton sa gagmay nga namuo nga dugo. Gahurot sila sa platelets, ang mga selula nga mopugong sa pagdugo, mao nga dali ka mapasa. Gigisi nila ang mga pula nga selula sa dugo samtang moagi, mao nga magluspad ka, kapoy ug gamay nga nagdalag. Ug gibabagan nila ang agos sa dugo sa mga organ, labi na ang utok, kasingkasing ug kidney.",
          "Atlung bage ing sabayan dang gawan deng malating mekulung dara. Ubusan da ing platelets, deng selula a mamigil king pamanaltal, anya malagua kang mapasa. Pupunitan da reng mapulang selula ning dara kabang lumipas, anya mamutla ka, mapagal at mabiyas-biyas. At balangan da ing dalakan ning dara king organ, lalu na king utak, pusu at bato.")),
   ("key", ("TMA is a medical emergency. Bruises plus confusion, chest pain or dark urine need the emergency room today, not a clinic appointment next week.",
            "Ang TMA ay medical emergency. Ang pasa kasabay ng pagkalito, sakit sa dibdib o maitim na ihi ay kailangang dalhin sa emergency room ngayon, hindi sa klinika sa susunod na linggo.",
            "Ang TMA usa ka medical emergency. Ang pasa uban ang kalibog, sakit sa dughan o itom nga ihi kinahanglan dad-on sa emergency room karon, dili sa klinika sa sunod semana.",
            "Ing TMA medical emergency ya. Ing pasa kayabe ning pamaglitu, sakit king salu o maitim a ibi kailangan dang idala king emergency room ngeni, ali king klinika king susunod a dominggu.")),
  ]},

 {"id": "p-signs", "pill": "Warning Signs",
  "tag": ("The Signs", "Ang mga Senyales", "Ang mga Timailhan", "Deng Tanda"),
  "h2": ("Warning signs to act on", "Mga senyales na dapat aksyunan", "Mga timailhan nga angay lihokan", "Deng tanda a dapat gawan aksiyun"),
  "blocks": [
   ("ul", [
     ("Bruises you cannot explain, or tiny red or purple dots on the legs (purpura)", "Mga pasang hindi maipaliwanag, o maliliit na pula o lilang tuldok sa binti (purpura)", "Mga pasa nga dili masaysay, o gagmay nga pula o ube nga tuldok sa bitiis (purpura)", "Pasa a e mapaliwanag, o malating mapula o ube a tuldok king bitis (purpura)"),
     ("Deep tiredness, shortness of breath on walking, looking pale", "Matinding pagod, hinihingal kapag naglalakad, namumutla", "Grabe nga kakapoy, naghangak kung maglakaw, nagluspad", "Sobrang kapagal, gagalgal nung lumakad, mamutla"),
     ("Confusion, trouble finding words, weakness or numbness of one side, a seizure", "Pagkalito, hirap maghanap ng salita, panghihina o pamamanhid ng isang bahagi, kombulsyon", "Kalibog, lisod mangita og pulong, kaluya o pamanhid sa usa ka bahin, kombulsyon", "Pamaglitu, mirap manintun amanu, pamanyupaya o pamanmanid ning metung a pilatan, kombulsiyon"),
     ("A severe headache that is new for you", "Matinding sakit ng ulo na bago sa iyo", "Grabe nga sakit sa ulo nga bag-o kanimo", "Sobrang sakit ning ulu a bayu keka"),
     ("Dark, tea-colored or very little urine", "Maitim, kulay-tsaa o kakaunting ihi", "Itom, kolor-tsa o gamay ra nga ihi", "Maitim, kulay-tsa o didikit a ibi"),
     ("Yellow eyes, chest pain, belly pain", "Naninilaw na mata, sakit sa dibdib, sakit ng tiyan", "Nagdalag nga mata, sakit sa dughan, sakit sa tiyan", "Mabiyas a mata, sakit king salu, sakit ning atyan"),
   ]),
   ("alert", "amber", "⚠️", ("Ask before any platelet transfusion", "Magtanong bago magsalin ng platelets", "Pangutana sa dili pa magsalin og platelets", "Mamakiramdam ka bayu magsalin platelets"),
    ("When platelets are very low, it seems natural to give platelets. In TTP this can feed the clots. Doctors give platelets in TTP only for life-threatening bleeding. If you or your relative has TTP and a platelet transfusion is ordered, it is fair to ask whether a hematologist has been consulted.",
     "Kapag napakababa ng platelets, parang natural na magsalin ng platelets. Sa TTP, maaari nitong palakihin ang mga namuong dugo. Nagsasalin lang ng platelets sa TTP kapag may pagdurugong nagbabanta sa buhay. Kung may TTP ka o ang kamag-anak mo at may utos na magsalin ng platelets, tama lang na itanong kung may hematologist nang kinonsulta.",
     "Kung ubos kaayo ang platelets, murag natural nga magsalin og platelets. Sa TTP, mahimo kining makadugang sa namuo nga dugo. Magsalin lang og platelets sa TTP kung adunay pagdugo nga makapatay. Kung ikaw o imong paryente adunay TTP ug adunay mando nga magsalin og platelets, angay lang pangutan-on kung nakonsulta na ba ang hematologist.",
     "Nung sobrang mababa ing platelets, kasing natural a magsalin platelets. King TTP, malyari nang palakian deng mekulung dara. Magsalin lang platelets king TTP nung atin pamanaltal a mamanganib king bie. Nung atin kang TTP o ing kamag-anak mu at atin utus a magsalin platelets, matuling lang ikutang nung mekonsulta na ing hematologist.")),
  ]},

 {"id": "p-why", "pill": "Why It Happens",
  "tag": ("The Cause", "Ang Sanhi", "Ang Hinungdan", "Ing Sangkan"),
  "h2": ("Why it happens: the missing scissors", "Bakit nangyayari: ang nawawalang gunting", "Nganong mahitabo: ang nawala nga gunting", "Nung obat mamalyari: ing mewalang gunting"),
  "blocks": [
   ("p", ("Your blood vessels release long, sticky strands of a protein called von Willebrand factor. They help platelets plug a cut. A blood enzyme called <strong>ADAMTS13</strong> works like scissors: it trims the strands so they stay short and do not catch platelets inside healthy vessels.",
          "Naglalabas ang iyong mga ugat ng mahahaba at malagkit na hibla ng protinang tinatawag na von Willebrand factor. Tinutulungan nito ang platelets na takpan ang sugat. Ang enzyme sa dugo na tinatawag na <strong>ADAMTS13</strong> ay parang gunting: ginugupit nito ang mga hibla para manatiling maikli at hindi makahuli ng platelets sa loob ng malulusog na ugat.",
          "Ang imong mga ugat magpagawas og taas ug pilit nga lanot sa protina nga gitawag og von Willebrand factor. Motabang kini sa platelets sa pagtapon sa samad. Ang enzyme sa dugo nga gitawag og <strong>ADAMTS13</strong> murag gunting: gigunting niini ang mga lanot aron magpabiling mubo ug dili makadakop og platelets sulod sa himsog nga ugat.",
          "Ing ugat mu palwalan dang malalawas at malagkit a hibla ning protina a aus dang von Willebrand factor. Saupan na ing platelets a takpan ing sugat. Ing enzyme king dara a aus dang <strong>ADAMTS13</strong> kasing gunting: gugupitan na reng hibla ban manatili lang maklak at e makadakup platelets king lalam ning masalusung a ugat.")),
   ("p", ("In TTP the scissors are missing. Most often the immune system makes antibodies against ADAMTS13 (immune TTP). Less often a person is born with too little of it (congenital TTP), which can first show up in a newborn or during pregnancy. Without the scissors, the strands grab platelets and form tiny clots.",
          "Sa TTP, nawawala ang gunting. Kadalasan, gumagawa ang immune system ng antibodies laban sa ADAMTS13 (immune TTP). Mas bihira, ipinanganak ang tao na kulang nito (congenital TTP), na maaaring unang lumabas sa bagong silang o habang nagbubuntis. Kapag walang gunting, hinuhuli ng mga hibla ang platelets at namumuo ang maliliit na dugo.",
          "Sa TTP, nawala ang gunting. Kasagaran, ang immune system mohimo og antibodies batok sa ADAMTS13 (immune TTP). Talagsaon, ang tawo natawo nga kulang niini (congenital TTP), nga mahimong unang makita sa bag-ong natawo o samtang nagmabdos. Kung walay gunting, dakpon sa mga lanot ang platelets ug maporma ang gagmay nga namuo nga dugo.",
          "King TTP, mawala ing gunting. Kalupagan, ing immune system gawa yang antibodies laban king ADAMTS13 (immune TTP). Mas bihira, mibait ya ing tau a kulang kaniti (congenital TTP), a malyaring mumuna yang lumwal king bayung mibait o kabang magdalang tau. Nung ala yang gunting, dakpan da reng hibla ing platelets at mabilug ing malating mekulung dara.")),
   ("key", ("The doctor will draw a blood sample for ADAMTS13 before the first plasma treatment. The result may take days, so treatment does not wait for it.",
            "Kukuha ang doktor ng dugo para sa ADAMTS13 bago ang unang plasma. Maaaring abutin ng ilang araw ang resulta, kaya hindi ito hinihintay bago magsimula ang gamutan.",
            "Mokuha ang doktor og dugo para sa ADAMTS13 sa dili pa ang unang plasma. Mahimong abton og pipila ka adlaw ang resulta, mao nga dili kini hulaton sa dili pa magsugod ang pagtambal.",
            "Kuang dara ing doktor para king ADAMTS13 bayu ing mumunang plasma. Malyaring abutan pilan a aldo ing resulta, anya e ne panayan bayu mumpisa ing gamutan.")),
  ]},

 {"id": "p-types", "pill": "Other Kinds",
  "tag": ("Other Causes", "Iba pang Sanhi", "Uban pang Hinungdan", "Aliwang Sangkan"),
  "h2": ("TTP's relatives: other kinds of TMA", "Mga kamag-anak ng TTP: iba pang uri ng TMA", "Mga paryente sa TTP: uban pang matang sa TMA", "Deng kamag-anak ning TTP: aliwang uri ning TMA"),
  "blocks": [
   ("p", ("Not every TMA is TTP. The same tiny clots can come from other causes, and the kidneys are often hit harder in these. Each has a different treatment, which is why the doctors ask many questions and run many tests.",
          "Hindi lahat ng TMA ay TTP. Ang parehong maliliit na namuong dugo ay maaaring galing sa ibang sanhi, at kadalasan mas tinatamaan ang bato sa mga ito. Magkakaiba ang gamutan ng bawat isa, kaya maraming tanong at pagsusuri ang mga doktor.",
          "Dili tanang TMA TTP. Ang parehas nga gagmay nga namuo nga dugo mahimong gikan sa ubang hinungdan, ug kasagaran mas naigo ang kidney niini. Lahi-lahi ang pagtambal sa matag usa, mao nga daghang pangutana ug pagsusi ang mga doktor.",
          "E sablang TMA TTP. Ing pareu a malating mekulung dara malyaring manibat king aliwang sangkan, at kalupagan mas tatamanan ing bato kareni. Aliwa-aliwa ing gamutan ning balang metung, anya dakal a kutang at pamanyusuri deng doktor.")),
   ("table", [("Kind", "Uri", "Matang", "Uri"), ("Clue", "Palatandaan", "Timailhan", "Tanda"), ("Main treatment", "Pangunahing gamutan", "Pangunang pagtambal", "Pangunang gamutan")], [
     [("TTP", "TTP", "TTP", "TTP"), ("Very low platelets, confusion; ADAMTS13 very low", "Napakababang platelets, pagkalito; napakababa ng ADAMTS13", "Ubos kaayo nga platelets, kalibog; ubos kaayo ang ADAMTS13", "Sobrang babang platelets, pamaglitu; sobrang baba ing ADAMTS13"), ("Plasma exchange, steroids, rituximab", "Plasma exchange, steroid, rituximab", "Plasma exchange, steroid, rituximab", "Plasma exchange, steroid, rituximab")],
     [("Complement disease (atypical HUS)", "Sakit sa complement (atypical HUS)", "Sakit sa complement (atypical HUS)", "Sakit king complement (atypical HUS)"), ("Kidneys badly hurt; may run in families", "Malubhang tinamaan ang bato; maaaring namamana", "Grabe nga naigo ang kidney; mahimong napanunod", "Malala ing tama ning bato; malyaring mamana"), ("Complement-blocking medicine; plasma if not available", "Gamot na humaharang sa complement; plasma kung wala", "Tambal nga mobabag sa complement; plasma kung wala", "Gamut a mamalang king complement; plasma nung ala")],
     [("Diarrhea HUS", "HUS mula sa pagtatae", "HUS gikan sa kalibanga", "HUS manibat king pamaglibang"), ("Bloody diarrhea first, often children", "Unang may madugong pagtatae, kadalasan mga bata", "Una adunay dugoon nga kalibanga, kasagaran mga bata", "Mumuna ing madarang pamaglibang, kalupagan anak"), ("Fluids, care of the kidneys, dialysis if needed", "Likido, pag-aalaga sa bato, dialysis kung kailangan", "Likido, pag-atiman sa kidney, dialysis kung kinahanglan", "Likidu, pamag-alaga king bato, dialysis nung kailangan")],
     [("Very high blood pressure", "Napakataas na presyon", "Taas kaayo nga presyon", "Sobrang matas a presyun"), ("Pressure above 200, blurred vision, kidney failure", "Presyong lampas 200, malabong paningin, pagpalya ng bato", "Presyon nga kapin sa 200, lubog nga panan-aw, pagkapakyas sa kidney", "Presyun a lampas 200, malabung panulip, pamalya ning bato"), ("Careful lowering of blood pressure", "Maingat na pagpapababa ng presyon", "Mainampingon nga pagpaubos sa presyon", "Maingat a pamababa ning presyun")],
     [("Pregnancy", "Pagbubuntis", "Pagmabdos", "Pamagdalang tau"), ("High blood pressure, liver problems late in pregnancy", "Mataas na presyon, problema sa atay sa huling bahagi ng pagbubuntis", "Taas nga presyon, problema sa atay sa ulahing bahin sa pagmabdos", "Matas a presyun, problema king atay king tauling pilatan ning pamagdalang tau"), ("Obstetric care; TTP must be ruled out", "Pangangalaga ng obstetrician; dapat tiyaking hindi TTP", "Pag-atiman sa obstetrician; kinahanglan masiguro nga dili TTP", "Pamag-alaga ning obstetrician; dapat siguradu nga e TTP")],
     [("Medicines, lupus, infection, cancer, transplant", "Gamot, lupus, impeksyon, kanser, transplant", "Tambal, lupus, impeksyon, kanser, transplant", "Gamut, lupus, impeksiyun, kanser, transplant"), ("Started after a new medicine or with another illness", "Nagsimula pagkatapos ng bagong gamot o kasabay ng ibang sakit", "Nagsugod human sa bag-ong tambal o uban sa laing sakit", "Megumpisa kaibat ning bayung gamut o kayabe ning aliwang sakit"), ("Stop the medicine, treat the cause", "Itigil ang gamot, gamutin ang sanhi", "Hunonga ang tambal, tambali ang hinungdan", "Tigilan ing gamut, gamutan ing sangkan")],
   ]),
   ("p", ("If your kidneys were badly damaged by a TMA, your nephrologist may look for complement disease before a kidney transplant, because some kinds can come back in a new kidney. Read more in our <a href=\"complement-mediated-kidney-disease.html\">complement-mediated kidney disease guide</a>.",
          "Kung malubhang napinsala ang iyong bato ng TMA, maaaring hanapin ng iyong nephrologist ang sakit sa complement bago ang kidney transplant, dahil ang ilang uri ay maaaring bumalik sa bagong bato. Basahin pa sa aming <a href=\"complement-mediated-kidney-disease.html\">gabay sa complement-mediated kidney disease</a>.",
          "Kung grabe nga nadaot ang imong kidney sa TMA, mahimong pangitaon sa imong nephrologist ang sakit sa complement sa dili pa ang kidney transplant, kay ang ubang matang mahimong mobalik sa bag-ong kidney. Basaha pa sa among <a href=\"complement-mediated-kidney-disease.html\">giya sa complement-mediated kidney disease</a>.",
          "Nung malala ing pamanyira ning TMA king bato mu, malyaring panintunan ning nephrologist mu ing sakit king complement bayu ing kidney transplant, uling deng aliwang uri malyaring mibalik king bayung bato. Basan me pa king kekaming <a href=\"complement-mediated-kidney-disease.html\">gabay king complement-mediated kidney disease</a>.")),
  ]},

 {"id": "p-treat", "pill": "Treatment",
  "tag": ("In the Hospital", "Sa Ospital", "Sa Ospital", "King Ospital"),
  "h2": ("How TTP is treated in the hospital", "Paano ginagamot ang TTP sa ospital", "Unsaon pagtambal sa TTP sa ospital", "Makananu yang gamutan ing TTP king ospital"),
  "blocks": [
   ("ul", [
     ("<strong>Plasma exchange.</strong> A machine removes your plasma, the liquid part of the blood that carries the antibodies, and replaces it with donor plasma that has the missing scissors. It runs through a tube placed in a large vein, usually daily, until the platelet count is normal.",
      "<strong>Plasma exchange.</strong> Inaalis ng makina ang iyong plasma, ang likidong bahagi ng dugo na may dalang antibodies, at pinapalitan ito ng plasma ng donor na may nawawalang gunting. Dumadaan ito sa tubong nakalagay sa malaking ugat, kadalasan araw-araw, hanggang maging normal ang platelets.",
      "<strong>Plasma exchange.</strong> Kuhaon sa makina ang imong plasma, ang likido nga bahin sa dugo nga nagdala sa antibodies, ug ilisan kini og plasma sa donor nga adunay nawala nga gunting. Moagi kini sa tubo nga gibutang sa dakong ugat, kasagaran adlaw-adlaw, hangtod mahimong normal ang platelets.",
      "<strong>Plasma exchange.</strong> Ing makina kuanan ne ing plasma mu, ing likidung pilatan ning dara a magdala antibodies, at sukluan neng plasma ning donor a atin ing mewalang gunting. Malyari ya king tubu a makabili king maragul a ugat, kalupagan aldo-aldo, anggang maging normal ing platelets."),
     ("<strong>Steroids</strong> calm the immune attack. They are given by drip for a few days, then as tablets that are slowly reduced.",
      "<strong>Ang steroid</strong> ay nagpapakalma sa atake ng immune system. Ibinibigay ito sa suwero sa loob ng ilang araw, pagkatapos ay tableta na unti-unting binabawasan.",
      "<strong>Ang steroid</strong> mopakalma sa pag-atake sa immune system. Ihatag kini pinaagi sa suwero sulod sa pipila ka adlaw, dayon tableta nga hinay-hinay nga kunhoran.",
      "<strong>Ing steroid</strong> pakalman ne ing atake ning immune system. Ibie ya king suwero king lalam ning pilan a aldo, kaibat tableta a dahan-dahan a bawasan."),
     ("<strong>Rituximab</strong> removes the cells that make the harmful antibody. It is given by drip, usually four doses. Before it, you will be tested for hepatitis B.",
      "<strong>Ang rituximab</strong> ay nag-aalis ng mga selulang gumagawa ng nakapipinsalang antibody. Ibinibigay ito sa suwero, kadalasan apat na dosis. Bago ito, susuriin ka para sa hepatitis B.",
      "<strong>Ang rituximab</strong> mokuha sa mga selula nga mohimo sa makadaot nga antibody. Ihatag kini pinaagi sa suwero, kasagaran upat ka dosis. Sa dili pa kini, susihon ka para sa hepatitis B.",
      "<strong>Ing rituximab</strong> ilako na reng selula a gagawa ning makasaktan a antibody. Ibie ya king suwero, kalupagan apat a dosis. Bayu iti, surian da ka para king hepatitis B."),
     ("<strong>Caplacizumab</strong> is a newer injection that stops platelets from sticking to the strands. It helps people recover faster and lowers the chance of TTP coming back early.",
      "<strong>Ang caplacizumab</strong> ay mas bagong iniksyon na pumipigil sa platelets na dumikit sa mga hibla. Nakatutulong ito para mas mabilis gumaling at bumababa ang tsansang bumalik agad ang TTP.",
      "<strong>Ang caplacizumab</strong> mas bag-ong indyeksyon nga mopugong sa platelets nga motapot sa mga lanot. Makatabang kini aron mas paspas mamaayo ug mokunhod ang kahigayonan nga mobalik dayon ang TTP.",
      "<strong>Ing caplacizumab</strong> mas bayung iniksiyun a mamigil king platelets a dumikit kareng hibla. Makasaup ya ban mas masikan mayap at bumaba ing tsansa a mibalik agad ing TTP."),
   ]),
   ("alert", "amber", "💬", ("An honest word about access in the Philippines", "Tapat na paalala tungkol sa makukuha sa Pilipinas", "Matinud-anon nga pahinumdom bahin sa makuha sa Pilipinas", "Tapat a paalala tungkul king akakua king Pilipinas"),
    ("Caplacizumab, and recombinant ADAMTS13 for the inherited form, are hard to get here and very costly. The ADAMTS13 blood test is often sent abroad and can take days or weeks. Most patients in the Philippines are treated with plasma exchange, steroids and rituximab, and most survive when these start early. Ask your team what is available for you.",
     "Ang caplacizumab, at ang recombinant ADAMTS13 para sa namamanang uri, ay mahirap makuha dito at napakamahal. Ang ADAMTS13 na pagsusuri ng dugo ay kadalasang ipinapadala sa ibang bansa at maaaring abutin ng ilang araw o linggo. Karamihan ng pasyente sa Pilipinas ay ginagamot ng plasma exchange, steroid at rituximab, at karamihan ay nabubuhay kapag maaga itong sinimulan. Itanong sa iyong team kung ano ang makukuha para sa iyo.",
     "Ang caplacizumab, ug ang recombinant ADAMTS13 para sa napanunod nga matang, lisod makuha diri ug mahal kaayo. Ang ADAMTS13 nga pagsusi sa dugo kasagaran ipadala sa gawas sa nasud ug mahimong abton og pipila ka adlaw o semana. Kadaghanan sa pasyente sa Pilipinas gitambalan og plasma exchange, steroid ug rituximab, ug kadaghanan mabuhi kung sayo kining sugdan. Pangutana sa imong team kung unsay makuha para kanimo.",
     "Ing caplacizumab, at ing recombinant ADAMTS13 para king mamanang uri, mirap lang akua keni at sobrang mal. Ing ADAMTS13 a pamanyusuri ning dara kalupagan ipadala king aliwang bayan at malyaring abutan pilan a aldo o dominggu. Ing kayaliwan a pasyente king Pilipinas gamutan dang plasma exchange, steroid at rituximab, at ing kayaliwan mabie nung maaga lang megumpisa. Ikutan me ing team mu nung nanu ing akakua para keka.")),
   ("p", ("Plasma comes from blood donors. One day of treatment for an adult can need about 15 bags (arithmetic for a 60 kg adult). Families are often asked to help find donors, so ask the blood bank early.",
          "Ang plasma ay galing sa mga nagdo-donate ng dugo. Ang isang araw ng gamutan para sa adult ay maaaring mangailangan ng mga 15 bag (kuwenta para sa 60 kg na adult). Kadalasang hinihilingan ang pamilya na tumulong humanap ng donor, kaya magtanong agad sa blood bank.",
          "Ang plasma gikan sa mga nagdonar og dugo. Ang usa ka adlaw sa pagtambal para sa hamtong mahimong manginahanglan og mga 15 ka bag (kuwenta para sa 60 kg nga hamtong). Kasagaran hangyoon ang pamilya nga motabang pangita og donor, mao nga pangutana dayon sa blood bank.",
          "Ing plasma manibat kareng mag-donate dara. Ing metung a aldo ning gamutan para king matua malyaring mangailangan dintang 15 a bag (kuwenta para king 60 kg a matua). Kalupagan sasabian ing pamilya a saup manintun donor, anya mamakiramdam kayu agad king blood bank.")),
  ]},

 {"id": "p-after", "pill": "After the Hospital",
  "tag": ("Going Home", "Pag-uwi", "Pag-uli", "Pamuli"),
  "h2": ("After the hospital: staying ahead of a relapse", "Pagkatapos ng ospital: maunahan ang pagbalik", "Human sa ospital: maunahan ang pagbalik", "Kaibat ning ospital: maunan ing pamibalik"),
  "blocks": [
   ("ul", [
     ("<strong>Blood tests on schedule.</strong> Platelet counts at first every week, then less often. Where possible, ADAMTS13 every 3 to 6 months: a falling level warns of relapse before you feel anything, and a few doses of rituximab can prevent it.",
      "<strong>Pagsusuri ng dugo sa takdang oras.</strong> Platelets sa simula bawat linggo, pagkatapos ay mas madalang. Kung posible, ADAMTS13 bawat 3 hanggang 6 na buwan: ang pagbaba nito ay babala ng pagbalik bago ka pa may maramdaman, at ang ilang dosis ng rituximab ay makapipigil dito.",
      "<strong>Pagsusi sa dugo sa saktong oras.</strong> Platelets sa sinugdanan matag semana, dayon mas talagsa. Kung mahimo, ADAMTS13 matag 3 hangtod 6 ka bulan: ang pag-us-os niini pasidaan sa pagbalik sa dili pa ka mobati og bisan unsa, ug ang pipila ka dosis sa rituximab makapugong niini.",
      "<strong>Pamanyusuri ning dara king takdang oras.</strong> Platelets king umpisa balang dominggu, kaibat mas bihira. Nung malyari, ADAMTS13 balang 3 anggang 6 a bulan: ing pamaba na babala ya ning pamibalik bayu ka pa makaramdam, at ing pilan a dosis ning rituximab malyari yang pigilan."),
     ("<strong>Take steroids exactly as tapered.</strong> Do not stop them suddenly. Check your blood sugar if you have diabetes.",
      "<strong>Inumin ang steroid ayon sa pagbabawas.</strong> Huwag itong biglang itigil. Suriin ang asukal sa dugo kung may diabetes ka.",
      "<strong>Imna ang steroid sumala sa pagkunhod.</strong> Ayaw kini kalit nga hunonga. Susiha ang asukal sa dugo kung adunay diabetes.",
      "<strong>Inuman me ing steroid agpang king pamanbawas.</strong> E me biglang tigilan. Surian me ing asukal king dara nung atin kang diabetes."),
     ("<strong>No aspirin or clopidogrel</strong> while on caplacizumab, and no new medicine or herbal remedy without asking.",
      "<strong>Walang aspirin o clopidogrel</strong> habang umiinom ng caplacizumab, at walang bagong gamot o halamang-gamot nang hindi nagtatanong.",
      "<strong>Walay aspirin o clopidogrel</strong> samtang naggamit og caplacizumab, ug walay bag-ong tambal o tambal nga tanom nga dili mangutana.",
      "<strong>Alang aspirin o clopidogrel</strong> kabang gagamit caplacizumab, at alang bayung gamut o gamut a tanaman nung e ka mamakiramdam."),
     ("<strong>Plan any pregnancy with your doctors.</strong> Pregnancy can trigger TTP. Tell your hematologist before you try to conceive.",
      "<strong>Planuhin ang pagbubuntis kasama ang iyong mga doktor.</strong> Maaaring magsimula ng TTP ang pagbubuntis. Sabihin sa iyong hematologist bago subukang magbuntis.",
      "<strong>Planoha ang pagmabdos uban sa imong mga doktor.</strong> Ang pagmabdos mahimong magpasugod sa TTP. Sultihi ang imong hematologist sa dili pa sulayan ang pagmabdos.",
      "<strong>Planuan ye ing pamagdalang tau kayabe reng doktor mu.</strong> Malyari nang pasimulan ning pamagdalang tau ing TTP. Sabian me ing hematologist mu bayu ka manyubuk magdalang tau."),
     ("<strong>Look after your heart, brain, kidneys and mood.</strong> Yearly blood pressure, urine and kidney checks. Many people feel anxious, low or forgetful after TTP; tell your team, because help exists.",
      "<strong>Alagaan ang iyong puso, utak, bato at damdamin.</strong> Taunang pagsusuri ng presyon, ihi at bato. Maraming tao ang nababalisa, nalulungkot o nagiging makakalimutin pagkatapos ng TTP; sabihin sa iyong team, dahil may tulong.",
      "<strong>Atimana ang imong kasingkasing, utok, kidney ug pamati.</strong> Tinuig nga pagsusi sa presyon, ihi ug kidney. Daghang tawo ang mabalaka, maguol o malimtanon human sa TTP; isulti sa imong team, kay adunay tabang.",
      "<strong>Alagaan me ing pusu, utak, bato at pamakiramdam mu.</strong> Taunang pamanyusuri ning presyun, ibi at bato. Dakal a tau ing mababalisa, malungkut o malilinwan kaibat ning TTP; sabian me ing team mu, uling atin saup."),
   ]),
   ("key", ("Keep a card in your wallet that says \"I have had TTP\", with your hematologist's number. In an emergency, it saves hours.",
            "Magdala ng card sa pitaka na nagsasabing \"Nagka-TTP ako\", kasama ang numero ng iyong hematologist. Sa emergency, nakatitipid ito ng ilang oras.",
            "Pagdala og card sa pitaka nga nag-ingon \"Nagka-TTP ko\", uban ang numero sa imong hematologist. Sa emergency, makadaginot kini og pipila ka oras.",
            "Magdala kang card king pitaka a makasulat \"Mekit kung TTP\", kayabe ing numeru ning hematologist mu. King emergency, makatipid yang pilan a oras.")),
  ]},

 {"id": "p-faq", "pill": "Questions",
  "tag": ("Your Questions", "Iyong mga Tanong", "Imong mga Pangutana", "Deng Kutang Mu"),
  "h2": ("Common questions", "Mga karaniwang tanong", "Kasagarang mga pangutana", "Deng karaniwang kutang"),
  "blocks": [
   ("faq", [
     (("Is TTP a kind of cancer or leukemia?", "Kanser o leukemia ba ang TTP?", "Kanser o leukemia ba ang TTP?", "Kanser o leukemia ya ing TTP?"),
      ("No. It is a blood clotting disorder, usually caused by the immune system. It is treated by hematologists, the same doctors who treat leukemia, which is why people sometimes worry.",
       "Hindi. Ito ay sakit sa pamumuo ng dugo, kadalasang dulot ng immune system. Ginagamot ito ng mga hematologist, ang parehong mga doktor na gumagamot ng leukemia, kaya minsan nag-aalala ang mga tao.",
       "Dili. Kini sakit sa pagpamuo sa dugo, kasagaran tungod sa immune system. Gitambalan kini sa mga hematologist, ang parehas nga mga doktor nga nagtambal sa leukemia, mao nga usahay mabalaka ang mga tawo.",
       "Ali. Sakit ya king pamamulung ning dara, kalupagan uli ning immune system. Gamutan de reng hematologist, deng pareung doktor a manggamut leukemia, anya nung kapilan mababalisa deng tau.")),
     (("Can I get TTP from a blood transfusion?", "Makukuha ba ang TTP sa pagsasalin ng dugo?", "Makuha ba ang TTP sa pagsalin og dugo?", "Akakua ya ing TTP king pamanyalin dara?"),
      ("No. TTP is not caught from blood or from other people. Donor plasma is part of the cure, and blood banks screen it for infections.",
       "Hindi. Hindi nakukuha ang TTP sa dugo o sa ibang tao. Bahagi ng lunas ang plasma ng donor, at sinusuri ito ng blood bank para sa impeksyon.",
       "Dili. Dili makuha ang TTP sa dugo o sa ubang tawo. Bahin sa tambal ang plasma sa donor, ug gisusi kini sa blood bank para sa impeksyon.",
       "Ali. E akakua ing TTP king dara o king aliwang tau. Pilatan ning lunas ing plasma ning donor, at surian de ning blood bank para king impeksiyun.")),
     (("Will my kidneys recover?", "Gagaling ba ang aking bato?", "Mamaayo ba ang akong kidney?", "Mayap ya pa ing bato ku?"),
      ("In TTP the kidneys usually recover well. In complement disease or very high blood pressure the damage can be greater, and some people need dialysis for a time or for good. Your nephrologist will follow your kidney numbers.",
       "Sa TTP, kadalasang gumagaling nang maayos ang bato. Sa sakit sa complement o napakataas na presyon, maaaring mas malala ang pinsala, at may mga nangangailangan ng dialysis nang pansamantala o pangmatagalan. Susubaybayan ng iyong nephrologist ang mga numero ng iyong bato.",
       "Sa TTP, kasagaran mamaayo og maayo ang kidney. Sa sakit sa complement o taas kaayo nga presyon, mahimong mas grabe ang kadaot, ug ang uban manginahanglan og dialysis sa makadiyot o hangtod sa hangtod. Bantayan sa imong nephrologist ang mga numero sa imong kidney.",
       "King TTP, kalupagan mayap a mayap ing bato. King sakit king complement o sobrang matas a presyun, malyaring mas malala ing pamanyira, at atin mangailangan dialysis pansamantala o panyampanaun. Bantayan ning nephrologist mu reng numeru ning bato mu.")),
     (("Can TTP come back?", "Maaari bang bumalik ang TTP?", "Mahimo bang mobalik ang TTP?", "Malyari yang mibalik ing TTP?"),
      ("Yes, immune TTP can return months or years later. That is why follow-up blood tests continue even when you feel well.",
       "Oo, maaaring bumalik ang immune TTP pagkalipas ng ilang buwan o taon. Kaya nagpapatuloy ang pagsusuri ng dugo kahit maayos ang pakiramdam mo.",
       "Oo, ang immune TTP mahimong mobalik human sa pipila ka bulan o tuig. Mao nga magpadayon ang pagsusi sa dugo bisan maayo ang imong pamati.",
       "Wa, ing immune TTP malyaring mibalik kaibat ning pilan a bulan o banwa. Anya tuloy-tuloy ing pamanyusuri ning dara agyang mayap ing pamakiramdam mu.")),
   ]),
   ("qlist", [
     ("Is this TTP or another kind of TMA? How sure are you?", "TTP ba ito o ibang uri ng TMA? Gaano kayo kasigurado?", "TTP ba kini o laing matang sa TMA? Unsa kamo kasiguro?", "TTP ya iti o aliwang uri ning TMA? Makananu kayu kasiguradu?"),
     ("Was my ADAMTS13 sample taken before plasma? When will the result come?", "Nakuha ba ang ADAMTS13 bago ang plasma? Kailan lalabas ang resulta?", "Nakuha ba ang ADAMTS13 sa dili pa ang plasma? Kanus-a mogawas ang resulta?", "Mekua ya ing ADAMTS13 bayu ing plasma? Kapilan lumwal ing resulta?"),
     ("How many days of plasma exchange do you expect, and how many donors do we need?", "Ilang araw ng plasma exchange ang inaasahan, at ilang donor ang kailangan namin?", "Pila ka adlaw sa plasma exchange ang gilauman, ug pila ka donor ang among kinahanglan?", "Pilan a aldo ning plasma exchange ing panayan, at pilan a donor ing kailangan mi?"),
     ("Is caplacizumab possible for me? If not, what is the plan?", "Posible ba ang caplacizumab para sa akin? Kung hindi, ano ang plano?", "Posible ba ang caplacizumab para nako? Kung dili, unsay plano?", "Malyari ya ing caplacizumab para kaku? Nung ali, nanu ing planu?"),
     ("How often should my blood be checked after I go home?", "Gaano kadalas dapat suriin ang aking dugo pag-uwi?", "Unsa ka kanunay susihon ang akong dugo inig-uli?", "Makananu kadalas dapat surian ing dara ku kaibat kung muli?"),
     ("Is it safe for me to get pregnant in the future?", "Ligtas ba akong magbuntis sa hinaharap?", "Luwas ba ako nga magmabdos sa umaabot?", "Ligtas ku bang magdalang tau king aldo-aldo?"),
   ]),
  ]},
]


def _d(en, tl, ceb, kap):
    return (en, tl, ceb, kap)


FIG_TEXT = {
 "o1": {"alt": "Overview poster: TTP and other thrombotic microangiopathies, tiny clots, big emergency. Six panels: tiny clots, warning signs, the missing scissors, other causes, treatment is urgent, after the hospital.",
        "desc": _d("The whole guide on one page: what happens, the warning signs, why, the other causes, urgent treatment and follow-up.",
                   "Ang buong gabay sa isang pahina: ano ang nangyayari, mga senyales, bakit, iba pang sanhi, madaliang gamutan at follow-up.",
                   "Ang tibuok giya sa usa ka panid: unsay mahitabo, mga timailhan, nganong mahitabo, ubang hinungdan, dinaliang pagtambal ug follow-up.",
                   "Ing sablang gabay king metung a bulung: nanu ing mamalyari, deng tanda, nung obat, aliwang sangkan, madaliang gamutan at follow-up."),
        "abbr": []},
 "p1": {"alt": "Infographic: warning signs of TTP around a seated Filipina: bruises or red dots, very tired and pale, confusion or slurred speech, severe headache, dark or little urine, yellow eyes; chest pain or seizure means call an ambulance.",
        "desc": _d("Six warning signs. Bruises plus any other sign means the emergency room today.",
                   "Anim na senyales. Pasa kasabay ng alinmang ibang senyales: emergency room ngayon.",
                   "Unom ka timailhan. Pasa uban ang bisan unsang laing timailhan: emergency room karon.",
                   "Anam a tanda. Pasa kayabe ning nanumang aliwang tanda: emergency room ngeni."),
        "abbr": []},
 "p2": {"alt": "Infographic: the missing scissors. Long sticky strands in a small blood vessel; with ADAMTS13 scissors working they are trimmed and blood flows; with scissors missing, platelets stick, tiny clots block flow and red cells are torn.",
        "desc": _d("ADAMTS13 trims the sticky strands. When it is missing, platelets stick and red cells tear.",
                   "Ginugupit ng ADAMTS13 ang malagkit na hibla. Kapag wala ito, dumidikit ang platelets at napupunit ang pulang selula.",
                   "Gigunting sa ADAMTS13 ang pilit nga lanot. Kung wala kini, motapot ang platelets ug magisi ang pula nga selula.",
                   "Gugupitan ning ADAMTS13 ing malagkit a hibla. Nung ala ya, dumikit ing platelets at mapunit ing mapulang selula."),
        "abbr": []},
 "p3": {"alt": "Infographic: treatment in the hospital in four steps: blood tests and a blood smear, plasma exchange replaces your plasma, steroids and rituximab calm the immune attack, platelets checked every day; some newer medicines are hard to get here.",
        "desc": _d("The four steps of hospital treatment, and an honest note on access to newer medicines.",
                   "Ang apat na hakbang ng gamutan sa ospital, at tapat na paalala sa mas bagong gamot.",
                   "Ang upat ka lakang sa pagtambal sa ospital, ug matinud-anon nga pahinumdom sa mas bag-ong tambal.",
                   "Ing apat a pamangan ning gamutan king ospital, at tapat a paalala king mas bayung gamut."),
        "abbr": []},
}
