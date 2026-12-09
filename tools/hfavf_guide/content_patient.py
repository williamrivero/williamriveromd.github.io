# -*- coding: utf-8 -*-
"""High-flow AV fistula and the heart: Patients & Families tab (EN / TL / CEB / KAP).

Each string tuple is (en, tl, ceb, kap). Translations are drafts for native-speaker review (TNOTE).
Facts come from Pinto et al., NDT 2026 (gfag261, the FLASH framework) and the other sources in refs.json.
"""

HERO_TAG = ("Dialysis Access and the Heart", "Access sa Dialysis at ang Puso", "Access sa Dialysis ug ang Kasingkasing", "Access king Dialysis at ing Pusu")

HERO_H1 = ("When the Fistula Works Too Well: <em>High-Flow Fistula and the Heart</em>",
           "Kapag Sobrang Lakas ng Fistula: <em>High-Flow Fistula at ang Puso</em>",
           "Kung Sobra ka Kusog ang Fistula: <em>High-Flow Fistula ug ang Kasingkasing</em>",
           "Nung Sobrang Sikan ing Fistula: <em>High-Flow Fistula at ing Pusu</em>")

HERO_SUB = (
    "Your fistula is your lifeline for dialysis. In a few people it carries so much blood that the heart has to work harder than it can. What the warning signs are, why extra water is checked first, which tests help, and how a fistula can be narrowed without losing it.",
    "Ang fistula mo ang iyong lifeline sa dialysis. Sa iilang tao, sobrang dami ng dugong dumadaan dito kaya mas napapagod ang puso kaysa kaya nito. Ano ang mga babala, bakit sobrang tubig ang unang tinitingnan, aling mga pagsusuri ang nakatutulong, at paano mapapakitid ang fistula nang hindi ito nawawala.",
    "Ang imong fistula mao ang imong lifeline sa dialysis. Sa pipila ka tawo, sobra kadaghan ang dugo nga moagi niini mao nga mas mokapoy ang kasingkasing kaysa makaya niini. Unsa ang mga timailhan, nganong ang sobra nga tubig ang unang susihon, unsang mga pagsusi ang makatabang, ug unsaon pagpaig-ot sa fistula nga dili kini mawala.",
    "Ing fistula mu ya ing lifeline mu king dialysis. King mangilan-ngilan a tau, sobrang dakal a dara ing dadalan kaniti anya mas mapagal ing pusu kesa king kakayan na. Nanu deng babala, nung obat ing sobrang danum ing mumunang lawan, nanu reng pamanigaral a makasaup, at nanu ing pamipaikit king fistula a ali ya mawala.",
)

URGENT = {
    "h": ("Go to the emergency room now if:", "Pumunta agad sa emergency room kung:", "Adto dayon sa emergency room kung:", "Lakwan me agad ing emergency room nung:"),
    "p": ("you are very short of breath at rest, cannot lie down without gasping, have chest pain, faint, or cough up pink frothy sputum. Do not wait for your next dialysis day. If your fistula arm suddenly becomes cold, numb, very painful or the fingers turn pale or blue, go now too.",
          "hirap na hirap kang huminga kahit nakapahinga, hindi ka makahiga nang hindi hinihingal, may sakit sa dibdib, nahimatay, o umuubo ng kulay-rosas na mabulang plema. Huwag hintayin ang susunod na araw ng dialysis. Kung biglang lumamig, namanhid, sobrang sumakit ang braso ng fistula, o pumutla o nangitim ang mga daliri, pumunta rin agad.",
          "grabe ang kalisod nimo pagginhawa bisan nagpahulay, dili ka makahigda nga dili maghangos, adunay sakit sa dughan, nakuyapan, o nag-ubo og pink nga bula-bula nga plema. Ayaw hulata ang sunod nga adlaw sa dialysis. Kung kalit nga mobugnaw, mamanhid, grabe ang sakit sa bukton sa fistula, o mamutla o mangitom ang mga tudlo, adto dayon usab.",
          "mirap kang manawa maski makapainawa ka, e ka makaili nung e ka mangagalgal, atin sakit ing salu mu, minayan ka, o mikuku kang malarang plema a mabulu. E mu panayan ing susunod a aldo ning dialysis. Nung bigla yang malamig, mamanhid, sobrang masakit ing gamat a atin fistula, o mamutla o mangitim deng taliri, lakwan me muri agad."),
}

CALL = {
    "h": ("Tell your dialysis team this week if:", "Sabihin sa iyong dialysis team ngayong linggo kung:", "Sultihi ang imong dialysis team karong semanaha kung:", "Sabian me ing dialysis team mu king dimingung iti nung:"),
    "p": ("you get breathless walking a short distance, need more pillows to sleep, your legs or belly are swelling, your heart races or pounds at rest, or your fistula has become much bigger, harder or more pulsing than before.",
          "hinihingal ka sa paglalakad nang malapit lang, kailangan mo ng mas maraming unan para makatulog, namamaga ang binti o tiyan mo, mabilis o malakas ang tibok ng puso kahit nakapahinga, o lumaki, tumigas o mas pumipintig ang fistula mo kaysa dati.",
          "maghangos ka sa paglakaw bisan duol ra, kinahanglan nimo og daghang unlan aron makatulog, naghubag ang imong bitiis o tiyan, paspas o kusog ang pitik sa kasingkasing bisan nagpahulay, o midako, migahi o mas mopitik ang imong fistula kaysa kaniadto.",
          "mangagalgal ka king pamanlakad maski malapit mu, kailangan mu dakal a unlan ban makatudtud, mamaga ing bitis o atian mu, masikan o malagua ing tibuk ning pusu maski makapainawa ka, o maragul, matagas o mas pipintig ing fistula mu kesa dati."),
}

ONE_MINUTE = {
    "h": ("The one-minute answer", "Ang sagot sa isang minuto", "Ang tubag sa usa ka minuto", "Ing sagot king metung a minutu"),
    "items": [
        ("A fistula is a shortcut between an artery and a vein. Blood rushes through it, so the heart pumps more blood every minute.",
         "Ang fistula ay shortcut sa pagitan ng artery at vein. Mabilis na dumadaan ang dugo rito, kaya mas maraming dugo ang binobomba ng puso bawat minuto.",
         "Ang fistula usa ka shortcut tali sa artery ug vein. Paspas nga moagi ang dugo niini, mao nga mas daghang dugo ang bombahon sa kasingkasing matag minuto.",
         "Ing fistula metung yang shortcut king pibatan ning artery at vein. Masikan a dadalan ing dara kaniti, anya mas dakal a dara ing bomban ning pusu balang minutu."),
        ("Most hearts adjust. In a few people, especially with a weak heart or a large upper-arm fistula, it becomes too much.",
         "Karamihan ng puso ay nakakaangkop. Sa iilan, lalo na kung mahina ang puso o malaki ang fistula sa itaas na braso, nagiging sobra ito.",
         "Kadaghanan sa kasingkasing makaangay. Sa pipila, ilabina kung luya ang kasingkasing o dako ang fistula sa ibabaw nga bukton, mahimong sobra kini.",
         "Kalupagan da reng pusu, makaangkup la. King mangilan-ngilan, lalu na nung malati ing pusu o maragul ing fistula king babo ning gamat, magin sobra ya."),
        ("Breathlessness is usually from extra water, so your team checks your dry weight first before blaming the fistula.",
         "Kadalasan, ang paghingal ay dahil sa sobrang tubig, kaya sinusuri muna ng team ang dry weight mo bago sisihin ang fistula.",
         "Kasagaran, ang paghangos tungod sa sobra nga tubig, mao nga susihon una sa team ang imong dry weight sa dili pa basolon ang fistula.",
         "Kalupagan, ing pangagalgal uli ning sobrang danum, anya surian ne pamu ning team ing dry weight mu bayu de sisian ing fistula."),
        ("If the fistula is really straining the heart, a surgeon can narrow it so you keep your access and your heart rests.",
         "Kung talagang pinapagod ng fistula ang puso, kayang paliitin ito ng surgeon para manatili ang access mo at makapagpahinga ang puso.",
         "Kung tinuod nga gikapoy sa fistula ang kasingkasing, mapaig-ot kini sa surgeon aron magpabilin ang imong access ug makapahulay ang kasingkasing.",
         "Nung tutung papagalan ning fistula ing pusu, apaikit ne ning surgeon ban maglagi ing access mu at makapainawa ing pusu."),
    ],
}

TNOTE = ("",
         "Paalala: draft pa ang salin na ito at hinihintay ang pagsusuri ng katutubong tagapagsalita. Ang Ingles na bersyon ang sinuri.",
         "Pahinumdom: draft pa kini nga hubad ug naghulat sa pagsusi sa lumad nga mamumulong. Ang Ingles nga bersyon ang nasusi.",
         "Paalala: draft pa ing salin a iti at manaya king pamanigaral ning katutubung manyalita. Ing Ingles a bersyun ing linawe.")

SECTIONS = [
 {"id": "p-shortcut", "pill": "The Shortcut",
  "tag": ("How It Works", "Paano Ito Gumagana", "Unsaon Kini Paglihok", "Komusta Ya Gagana"),
  "h2": ("Your fistula is a shortcut for blood", "Ang fistula mo ay shortcut ng dugo", "Ang imong fistula usa ka shortcut sa dugo", "Ing fistula mu shortcut ya ning dara"),
  "blocks": [
   ("intro", ("An <strong>arteriovenous (AV) fistula</strong> is made by joining an artery to a vein in your arm. Blood from the artery rushes straight into the vein, which grows big and strong enough for the dialysis needles. That is why it buzzes under your fingers. It is the safest long-term access for dialysis.",
              "Ang <strong>arteriovenous (AV) fistula</strong> ay ginagawa sa pagdugtong ng artery at vein sa braso. Ang dugo mula sa artery ay tuloy-tuloy na pumapasok sa vein, kaya lumalaki at lumalakas ito para sa karayom ng dialysis. Kaya ito umuugong sa ilalim ng daliri mo. Ito ang pinakaligtas na pangmatagalang access sa dialysis.",
              "Ang <strong>arteriovenous (AV) fistula</strong> gihimo pinaagi sa pagdugtong sa artery ug vein sa bukton. Ang dugo gikan sa artery diretso nga mosulod sa vein, mao nga modako ug mokusog kini para sa dagom sa dialysis. Mao nga kini mohagunghong ilalom sa imong tudlo. Kini ang labing luwas nga dugay nga access sa dialysis.",
              "Ing <strong>arteriovenous (AV) fistula</strong> gagawan king pamanugpung king artery at vein king gamat. Ing dara manibat king artery tuloy-tuloy a lulub king vein, anya maragul at masikan ya para king karayum ning dialysis. Yan ing sangkan nung obat mangugung ya king lalam ning taliri mu. Iti ing pekaligtas a malawak a access king dialysis.")),
   ("p", ("Because blood skips the small vessels of the hand, it returns to the heart faster. The heart answers by pumping more blood each minute. Most hearts adjust to this without trouble. A fistula in the upper arm usually carries more blood than one at the wrist.",
          "Dahil nilalaktawan ng dugo ang maliliit na ugat ng kamay, mas mabilis itong bumabalik sa puso. Sumasagot ang puso sa pagbomba ng mas maraming dugo bawat minuto. Karamihan ng puso ay nakaaangkop dito nang walang problema. Ang fistula sa itaas na braso ay kadalasang may mas maraming dugo kaysa sa pulso.",
          "Tungod kay laktawan sa dugo ang gagmay nga ugat sa kamot, mas paspas kini mobalik sa kasingkasing. Motubag ang kasingkasing pinaagi sa pagbomba og mas daghang dugo matag minuto. Kadaghanan sa kasingkasing makaangay niini nga walay problema. Ang fistula sa ibabaw nga bukton kasagaran mas daghan og dugo kaysa sa pulso.",
          "Uling likwan ning dara ding malating ugat ning gamat, mas masikan yang mibalik king pusu. Sasagut ing pusu king pamamomba mas dakal a dara balang minutu. Kalupagan da reng pusu, makaangkup la kaniti a alang problema. Ing fistula king babo ning gamat kalupagan mas dakal a dara kesa king pulsu.")),
   ("fig", "p1"),
   ("p", ("In a few people the extra work becomes too much. This is more likely when the heart was already weak or stiff, when there is anemia, when extra water is not removed, or when the fistula has grown very large over the years. Doctors call this a <strong>high-flow fistula</strong> that the body does not tolerate.",
          "Sa iilang tao, nagiging sobra ang dagdag na trabaho. Mas malamang ito kung mahina o matigas na ang puso, kung may anemia, kung hindi natatanggal ang sobrang tubig, o kung lumaki nang husto ang fistula sa paglipas ng taon. Tinatawag ito ng doktor na <strong>high-flow fistula</strong> na hindi kinakaya ng katawan.",
          "Sa pipila ka tawo, mahimong sobra ang dugang nga trabaho. Mas lagmit kini kung luya o gahi na ang kasingkasing, kung adunay anemia, kung dili makuha ang sobra nga tubig, o kung midako pag-ayo ang fistula sa paglabay sa mga tuig. Gitawag kini sa doktor og <strong>high-flow fistula</strong> nga dili makaya sa lawas.",
          "King mangilan-ngilan a tau, magin sobra ing dagdag a obra. Mas malagua iti nung malati o matagas ne ing pusu, nung atin anemia, nung e makua ing sobrang danum, o nung maragul ne ing fistula kaibat ning dakal a banwa. Aus de reng doktor iting <strong>high-flow fistula</strong> a e kaya ning katawan.")),
  ]},

 {"id": "p-signs", "pill": "Warning Signs",
  "tag": ("The Signs", "Ang mga Senyales", "Ang mga Timailhan", "Deng Tanda"),
  "h2": ("Signs the heart may be struggling", "Mga senyales na nahihirapan ang puso", "Mga timailhan nga naglisod ang kasingkasing", "Deng tanda a mirap ing pusu"),
  "blocks": [
   ("ul", [
     ("Short of breath when walking, climbing stairs or lying flat", "Hinihingal kapag naglalakad, umaakyat ng hagdan o nakahiga nang patag", "Maghangos kung maglakaw, mosaka sa hagdan o mohigda nga patag", "Mangagalgal nung manlakad, mukyat king aldan o maki-ili a patag"),
     ("Needing two or three pillows, or waking up gasping at night", "Kailangan ng dalawa o tatlong unan, o nagigising na hinihingal sa gabi", "Nagkinahanglan og duha o tulo ka unlan, o mahigmata nga naghangos sa gabii", "Kailangan adwa o atlung unlan, o mamuktu a mangagalgal king bengi"),
     ("Swollen legs, a bloated belly or a tight feeling under the right ribs", "Namamagang binti, kumakalaking tiyan o masikip na pakiramdam sa ilalim ng kanang tadyang", "Naghubag nga bitiis, nagbutod nga tiyan o hugot nga pagbati ilalom sa tuong gusok", "Mamagang bitis, lumalaking atian o masikip a pakiramdam king lalam ning wanan a tagyang"),
     ("Heart racing or pounding even at rest; tiring easily", "Mabilis o malakas na tibok ng puso kahit nakapahinga; madaling mapagod", "Paspas o kusog nga pitik sa kasingkasing bisan nagpahulay; dali kapoy", "Masikan o malagua a tibuk ning pusu maski makapainawa; malagua kang mapagal"),
     ("Low blood pressure or cramps during dialysis that are new for you", "Bagong mababang presyon o pulikat habang nagda-dialysis", "Bag-ong ubos nga presyon o kalambre samtang nag-dialysis", "Bayung mababang presyun o kalambre kabang mag-dialysis"),
   ]),
   ("alert", "amber", "💪",
    ("Look at the fistula arm too", "Tingnan din ang braso ng fistula", "Tan-awa usab ang bukton sa fistula", "Lawan me muri ing gamat a atin fistula"),
    ("A fistula that has become very large, bulging or strongly pulsing, a hand that is cold, pale or numb, or an arm that swells, should be shown to your team. These can be separate fistula problems, and they matter too.",
     "Ang fistula na lumaki nang husto, umuumbok o malakas pumintig, kamay na malamig, maputla o manhid, o brasong namamaga ay dapat ipakita sa iyong team. Maaaring hiwalay na problema ito ng fistula, at mahalaga rin ang mga ito.",
     "Ang fistula nga midako pag-ayo, nagbukol o kusog mopitik, kamot nga bugnaw, luspad o manhid, o bukton nga naghubag angay ipakita sa imong team. Mahimong lain nga problema kini sa fistula, ug importante usab kini.",
     "Ing fistula a maragul ne, makaumbuk o masikan a pipintig, gamat a malamig, maputla o manhid, o gamat a mamaga, dapat ipakit king team mu. Malyari lang aliwang problema ning fistula, at mayalaga la muri.")),
   ("key", ("Never press, tie or squeeze your own fistula to \"test\" it, and never let anyone take blood pressure or put a tight band on that arm.",
            "Huwag kailanman diinan, talian o pisilin ang sarili mong fistula para \"subukan\" ito, at huwag hayaang kunan ng presyon o lagyan ng masikip na tali ang brasong iyon.",
            "Ayaw gyud pislita, higti o pugsa ang imong fistula aron \"sulayan\" kini, ug ayaw tugoti nga kuhaan og presyon o butangan og hugot nga higot kana nga bukton.",
            "E mu kailanman pindutan, talian o pisilan ing sarili mung fistula ban \"subukan\" ya, at e mu paburen a kuanan presyun o lagyan masikip a tali ing gamat a ita.")),
  ]},

 {"id": "p-water", "pill": "Water First",
  "tag": ("Check the Water First", "Tubig Muna ang Tingnan", "Tubig Una ang Tan-awon", "Danum Pamu ing Lawan"),
  "h2": ("Extra water is the most common reason", "Ang sobrang tubig ang pinakakaraniwang dahilan", "Ang sobra nga tubig mao ang labing kasagarang hinungdan", "Ing sobrang danum ya ing pekakaraniwan a sangkan"),
  "blocks": [
   ("p", ("Most people on dialysis who become breathless have too much water in the body, not a fistula problem. Water that is not removed fills the lungs and stretches the heart. So your team will first make sure your <strong>dry weight</strong>, the weight you should reach at the end of dialysis, is right.",
          "Karamihan ng nagda-dialysis na hinihingal ay may sobrang tubig sa katawan, hindi problema sa fistula. Ang tubig na hindi natatanggal ay pumupuno sa baga at binabanat ang puso. Kaya titiyakin muna ng team na tama ang iyong <strong>dry weight</strong>, ang timbang na dapat mong maabot sa dulo ng dialysis.",
          "Kadaghanan sa nag-dialysis nga naghangos adunay sobra nga tubig sa lawas, dili problema sa fistula. Ang tubig nga dili makuha mopuno sa baga ug mobanat sa kasingkasing. Busa sigurohon una sa team nga husto ang imong <strong>dry weight</strong>, ang timbang nga angay nimong maabot sa katapusan sa dialysis.",
          "Kalupagan da reng mag-dialysis a mangagalgal, atin sobrang danum king katawan, e problema ning fistula. Ing danum a e makua pupnan ne ing baga at binatan ne ing pusu. Anya siguraduan na pamu ning team nung tama ing <strong>dry weight</strong> mu, ing timbang a dapat mung abutan king kapupusan ning dialysis.")),
   ("ul", [
     ("<strong>Less salt</strong> means less thirst and less water to remove. Go easy on tuyo, bagoong, instant noodles, canned goods and patis.", "<strong>Mas kaunting asin</strong>, mas kaunting uhaw at tubig na tatanggalin. Bawasan ang tuyo, bagoong, instant noodles, de-lata at patis.", "<strong>Gamay nga asin</strong>, gamay nga uhaw ug tubig nga kuhaon. Hinayhinay sa buwad, ginamos, instant noodles, de-lata ug patis.", "<strong>Mas dikit a asin</strong>, mas dikit a pamangaw at danum a kuanan. Bawasan ing tuyu, bagoong, instant noodles, de-lata at patis."),
     ("<strong>Do not skip or shorten sessions.</strong> If you dialyze only twice a week, ask whether a third session would help your heart.", "<strong>Huwag lumiban o paikliin ang sesyon.</strong> Kung dalawang beses ka lang sa isang linggo, itanong kung makatutulong sa puso ang ikatlong sesyon.", "<strong>Ayaw laktawi o pamub-a ang sesyon.</strong> Kung kaduha ra ka sa usa ka semana, pangutana kung makatabang sa kasingkasing ang ikatulo nga sesyon.", "<strong>E mu likwan o paklian ing sesyun.</strong> Nung makaduang besis mu king metung a dimingu, mamakiramdam ka nung makasaup king pusu ing katlung sesyun."),
     ("<strong>Treat anemia.</strong> Low blood count makes the heart pump harder, on top of the fistula.", "<strong>Gamutin ang anemia.</strong> Ang mababang dugo ay nagpapahirap pa sa puso, dagdag sa fistula.", "<strong>Tambali ang anemia.</strong> Ang ubos nga dugo makapakusog pa sa trabaho sa kasingkasing, dugang sa fistula.", "<strong>Gamutan ing anemia.</strong> Ing mababang dara pamirap pa king pusu, dagdag king fistula."),
   ]),
   ("p", ("If you are still breathless after the extra water is gone and other causes are treated, that is when the fistula is looked at more closely.",
          "Kung hinihingal ka pa rin matapos maalis ang sobrang tubig at magamot ang ibang sanhi, saka masusing titingnan ang fistula.",
          "Kung naghangos ka gihapon human makuha ang sobra nga tubig ug matambalan ang ubang hinungdan, didto na susihon pag-ayo ang fistula.",
          "Nung mangagalgal ka pa murin kaibat dang ikua ing sobrang danum at gamutan ing aliwang sangkan, kaybat na ing pamanyuri king fistula.")),
  ]},

 {"id": "p-tests", "pill": "Tests",
  "tag": ("Tests", "Mga Pagsusuri", "Mga Pagsusi", "Deng Pamanigaral"),
  "h2": ("Tests your team may do", "Mga pagsusuring maaaring gawin ng team", "Mga pagsusi nga mahimong buhaton sa team", "Deng pamanigaral a malyaring gawan ning team"),
  "blocks": [
   ("p", ("No single number tells whether your fistula is too much for your heart. The team puts several painless tests together:",
          "Walang iisang numero na nagsasabi kung sobra ang fistula para sa puso mo. Pinagsasama ng team ang ilang pagsusuring hindi masakit:",
          "Walay usa ka numero nga mosulti kung sobra ang fistula para sa imong kasingkasing. Tingubon sa team ang pipila ka pagsusi nga dili sakit:",
          "Alang metung a numeru a mamaliwag nung sobra ing fistula para king pusu mu. Pisamban ning team ing pilan a pamanigaral a e masakit:")),
   ("ul", [
     ("<strong>Fistula flow by ultrasound:</strong> how many liters of blood pass through the fistula each minute. About 2 liters a minute or more is a signal to look at the heart, not a reason by itself to operate.", "<strong>Daloy ng fistula sa ultrasound:</strong> ilang litro ng dugo ang dumadaan sa fistula bawat minuto. Mga 2 litro bawat minuto o higit pa ay senyales para tingnan ang puso, hindi sapat na dahilan para operahan.", "<strong>Agos sa fistula pinaagi sa ultrasound:</strong> pila ka litro sa dugo ang moagi sa fistula matag minuto. Mga 2 ka litro matag minuto o labaw pa timailhan aron tan-awon ang kasingkasing, dili igo nga hinungdan aron operahan.", "<strong>Daluy ning fistula king ultrasound:</strong> pilan a litru a dara ing dadalan king fistula balang minutu. Mgá 2 litru balang minutu o mas dakal, tanda ban lawan ing pusu, e sapat a sangkan ban operan."),
     ("<strong>Heart ultrasound (echo):</strong> the size and strength of both sides of the heart and the pressure in the lungs.", "<strong>Ultrasound ng puso (echo):</strong> laki at lakas ng magkabilang panig ng puso at presyon sa baga.", "<strong>Ultrasound sa kasingkasing (echo):</strong> gidak-on ug kusog sa duha ka kilid sa kasingkasing ug presyon sa baga.", "<strong>Ultrasound ning pusu (echo):</strong> karagul at sikan ning adwang lugal ning pusu at presyun king baga."),
     ("<strong>Lung ultrasound:</strong> finds hidden water in the lungs, often before you feel it.", "<strong>Ultrasound ng baga:</strong> nakikita ang nakatagong tubig sa baga, kadalasan bago mo pa maramdaman.", "<strong>Ultrasound sa baga:</strong> makita ang natago nga tubig sa baga, kasagaran sa dili pa nimo mabati.", "<strong>Ultrasound ning baga:</strong> akakit ing makatagung danum king baga, kalupagan bayu mu pa marandaman."),
     ("<strong>Ultrasound of the neck vein, liver and kidney veins:</strong> shows whether blood is backing up on the right side of the heart.", "<strong>Ultrasound ng ugat sa leeg, atay at bato:</strong> nakikita kung umaatras ang dugo sa kanang bahagi ng puso.", "<strong>Ultrasound sa ugat sa liog, atay ug kidney:</strong> makita kung mobalik ang dugo sa tuong bahin sa kasingkasing.", "<strong>Ultrasound ning ugat king batal, atay at batu:</strong> akakit nung mamurin ing dara king wanan a lugal ning pusu."),
   ]),
   ("fig", "p2"),
   ("p", ("Tests are often repeated after extra water is removed, because water changes the results. Seeing what improves and what stays tells the team where the problem lies.",
          "Madalas inuulit ang pagsusuri matapos tanggalin ang sobrang tubig, dahil binabago ng tubig ang resulta. Ang nakikitang bumubuti at nananatili ang nagsasabi sa team kung saan ang problema.",
          "Kasagaran usbon ang pagsusi human makuha ang sobra nga tubig, kay ang tubig makausab sa resulta. Ang makita nga mouayo ug magpabilin mosulti sa team kung asa ang problema.",
          "Malagua lang ulitan deng pamanigaral kaibat dang ikua ing sobrang danum, uling ing danum babaluan ne ing resulta. Ing akakit a mumayap at maglagi ya ing mamaliwag king team nung nukarin ing problema.")),
  ]},

 {"id": "p-fixes", "pill": "Treatment",
  "tag": ("Treatment", "Paggamot", "Pagtambal", "Panggamut"),
  "h2": ("If the fistula is straining the heart", "Kung pinapagod ng fistula ang puso", "Kung gikapoy sa fistula ang kasingkasing", "Nung papagalan ning fistula ing pusu"),
  "blocks": [
   ("p", ("When the flow is high <em>and</em> the heart or lungs show real strain that does not go away with good water control, the team can reduce the flow.",
          "Kapag mataas ang daloy <em>at</em> may tunay na hirap ang puso o baga na hindi nawawala kahit maayos ang kontrol sa tubig, maaaring bawasan ng team ang daloy.",
          "Kung taas ang agos <em>ug</em> adunay tinuod nga kalisod ang kasingkasing o baga nga dili mawala bisan maayo ang pagkontrol sa tubig, mahimong kunhoran sa team ang agos.",
          "Nung matas ing daluy <em>at</em> atin tutung kasakitan ing pusu o baga a e mawala maski mayap ing kontrol king danum, malyaring bawasan ning team ing daluy.")),
   ("table",
    [("Option", "Opsyon", "Kapilian", "Opsyun"), ("What it does", "Ano ang ginagawa", "Unsay buhaton", "Nanu ing gawan"), ("Keeps the access?", "Nananatili ang access?", "Magpabilin ang access?", "Maglagi ing access?")],
    [
     [("Banding or narrowing", "Banding o pagpapakitid", "Banding o pagpaig-ot", "Banding o pamipaikit"),
      ("A small operation narrows the fistula near its start so less blood rushes through", "Maliit na operasyon na nagpapakitid sa fistula malapit sa simula para mas kaunting dugo ang dumaan", "Gamay nga operasyon nga mopaig-ot sa fistula duol sa sinugdanan aron gamay ra nga dugo ang moagi", "Malating operasyun a pipaikit king fistula malapit king pamagumpisa na ban didikit a dara ing dalan"),
      ("Yes, usually", "Oo, kadalasan", "Oo, kasagaran", "Wa, kalupagan")],
     [("Closing the fistula", "Pagsara ng fistula", "Pagsira sa fistula", "Pamanyara king fistula"),
      ("Stops the shortcut completely", "Tuluyang pinipigilan ang shortcut", "Hingpit nga pugngan ang shortcut", "Tuluyang pitnan ing shortcut"),
      ("No; used after a kidney transplant, or when another access is ready", "Hindi; ginagamit matapos ang kidney transplant, o kapag handa na ang ibang access", "Dili; gamiton human sa kidney transplant, o kung andam na ang laing access", "Ali; gagamitan kaibat ning kidney transplant, o nung handa ne ing aliwang access")],
    ]),
   ("p", ("In studies, narrowing a high-flow fistula lowered the flow and the heart's workload, and many patients breathed easier. After a successful kidney transplant, closing an unused fistula reduced the size of the heart muscle within six months.",
          "Sa mga pag-aaral, ang pagpapakitid ng high-flow fistula ay nagpababa ng daloy at ng trabaho ng puso, at maraming pasyente ang gumaan ang paghinga. Matapos ang matagumpay na kidney transplant, ang pagsara ng hindi na ginagamit na fistula ay nagpaliit sa kalamnan ng puso sa loob ng anim na buwan.",
          "Sa mga pagtuon, ang pagpaig-ot sa high-flow fistula mipaubos sa agos ug sa trabaho sa kasingkasing, ug daghang pasyente ang migaan ang pagginhawa. Human sa malampusong kidney transplant, ang pagsira sa wala na gamita nga fistula mipagamay sa kaunoran sa kasingkasing sulod sa unom ka bulan.",
          "King deng pag-aral, ing pamipaikit king high-flow fistula pababan ne ing daluy at ing obra ning pusu, at dakal a pasyenti ing mininawa mayap. Kaibat ning mayap a kidney transplant, ing pamanyara king fistula a e na gagamitan pipalati ne ing laman ning pusu king lalam ning anam a bulan.")),
   ("alert", "teal", "🤝",
    ("A team decision", "Desisyon ng buong team", "Desisyon sa tibuok team", "Desisyun ning sablang team"),
    ("Your nephrologist, cardiologist and vascular surgeon decide together, with you. The goal is to rest the heart while keeping a working access, not to reach one magic flow number.",
     "Magkakasamang nagpapasya ang iyong nephrologist, cardiologist at vascular surgeon, kasama ka. Ang layunin ay makapagpahinga ang puso habang may gumaganang access, hindi ang maabot ang isang mahiwagang numero ng daloy.",
     "Magtinabangay sa pagdesisyon ang imong nephrologist, cardiologist ug vascular surgeon, uban kanimo. Ang tumong mao nga makapahulay ang kasingkasing samtang adunay naglihok nga access, dili ang pag-abot sa usa ka milagrosong numero sa agos.",
     "Pisamban dang magdesisyun ing nephrologist, cardiologist at vascular surgeon mu, kayabe ka. Ing panuntunan, makapainawa ing pusu kabang atin gagana a access, e ing pamanabut king metung a milagrosung numeru ning daluy.")),
  ]},

 {"id": "p-care", "pill": "Questions",
  "tag": ("Living With It", "Pamumuhay Kasama Nito", "Pagpuyo Uban Niini", "Pamamuyu Kayabe Na"),
  "h2": ("Questions to ask, and common worries", "Mga tanong na itatanong, at karaniwang alalahanin", "Mga pangutana, ug kasagarang kabalaka", "Deng kutang, at karaniwang pamagaalala"),
  "blocks": [
   ("qlist", [
     ("Is my fistula's flow high? Has it been measured?", "Mataas ba ang daloy ng fistula ko? Nasukat na ba?", "Taas ba ang agos sa akong fistula? Nasukod na ba?", "Matas ya ing daluy ning fistula ku? Misukat ne?"),
     ("Is my dry weight still right for me?", "Tama pa ba ang dry weight ko?", "Husto pa ba ang akong dry weight?", "Tama ya pa ing dry weight ku?"),
     ("Do I need an echo of my heart?", "Kailangan ko ba ng echo ng puso?", "Kinahanglan ba nako og echo sa kasingkasing?", "Kailangan ku pa echo ning pusu?"),
     ("Would a third dialysis session each week help my heart?", "Makatutulong ba sa puso ko ang ikatlong sesyon bawat linggo?", "Makatabang ba sa akong kasingkasing ang ikatulo nga sesyon matag semana?", "Makasaup ya king pusu ku ing katlung sesyun balang dimingu?"),
     ("If the fistula needs narrowing, who will do it and will I keep it?", "Kung kailangang paliitin ang fistula, sino ang gagawa at mananatili ba ito?", "Kung kinahanglan paig-oton ang fistula, kinsa ang mobuhat ug magpabilin ba kini?", "Nung kailangan paikitan ing fistula, ninu ing gawa at maglagi ya?"),
   ]),
   ("faq", [
     (("Is a strong buzz a bad sign?", "Masamang senyales ba ang malakas na ugong?", "Daotan ba nga timailhan ang kusog nga hagunghong?", "Masamang tanda ya ing masikan a ugung?"),
      ("No. A steady buzz (the thrill) means the fistula is open and working. What matters is how your heart and lungs are doing, and whether the fistula keeps growing or the hand becomes cold or numb.",
       "Hindi. Ang tuloy-tuloy na ugong (thrill) ay nangangahulugang bukas at gumagana ang fistula. Ang mahalaga ay ang kalagayan ng puso at baga mo, at kung patuloy na lumalaki ang fistula o lumalamig o namamanhid ang kamay.",
       "Dili. Ang padayon nga hagunghong (thrill) nagpasabot nga abli ug molihok ang fistula. Ang importante mao ang kahimtang sa imong kasingkasing ug baga, ug kung padayon nga modako ang fistula o mobugnaw o mamanhid ang kamot.",
       "Ali. Ing tuloy-tuloy a ugung (thrill) kayulugan na, bukas at gagana ing fistula. Ing mayalaga ya ing kalagayan ning pusu at baga mu, at nung tuloy-tuloy yang maragul ing fistula o malamig o mamanhid ing gamat.")),
     (("Will I lose my fistula if the heart is affected?", "Mawawala ba ang fistula ko kung apektado ang puso?", "Mawala ba ang akong fistula kung apektado ang kasingkasing?", "Mawala ya ing fistula ku nung apektadu ing pusu?"),
      ("Usually not. Water control comes first, and when the fistula itself is the problem, narrowing it keeps it usable. Closing it is kept for special situations, such as after a transplant.",
       "Kadalasan ay hindi. Kontrol sa tubig ang una, at kung ang fistula mismo ang problema, ang pagpapakitid nito ay nagpapanatili ritong magagamit. Ang pagsara ay para sa espesyal na sitwasyon, gaya ng matapos ang transplant.",
       "Kasagaran dili. Ang pagkontrol sa tubig ang una, ug kung ang fistula mismo ang problema, ang pagpaig-ot niini magpabilin nga magamit kini. Ang pagsira para sa espesyal nga sitwasyon, sama human sa transplant.",
       "Kalupagan ali. Ing kontrol king danum ing mumuna, at nung ing fistula mismu ing problema, ing pamipaikit kaniti pamalagi ban agamit ya pa. Ing pamanyara para king espesyal a kalagayan, antimo kaibat ning transplant.")),
     (("I had a transplant. Should my old fistula be closed?", "Nagpa-transplant ako. Dapat bang isara ang luma kong fistula?", "Nagpa-transplant ko. Angay ba isira ang akong daan nga fistula?", "Mepa-transplant ku. Dapat ya bang isara ing dati kung fistula?"),
      ("Not automatically. A trial showed the heart muscle shrank after closure in stable transplant patients, but whether this prevents heart events is not yet proven, and the fistula can be a backup if the kidney fails. Discuss it with your transplant team.",
       "Hindi awtomatiko. Ipinakita ng isang trial na lumiit ang kalamnan ng puso matapos isara sa mga matatag na transplant patient, pero hindi pa napapatunayang naiiwasan nito ang atake sa puso, at maaaring reserba ang fistula kung bumigay ang bato. Pag-usapan ito kasama ang iyong transplant team.",
       "Dili awtomatik. Gipakita sa usa ka trial nga migamay ang kaunoran sa kasingkasing human isira sa mga lig-on nga transplant patient, apan wala pa mapamatud-i nga malikayan niini ang atake sa kasingkasing, ug mahimong reserba ang fistula kung mapakyas ang kidney. Hisgoti kini uban sa imong transplant team.",
       "E awtomatiku. Pepakit ning metung a trial a mekalati ing laman ning pusu kaibat dang isara kareng matibe a transplant patient, pero e pa mapatunayan nung malikwan na ing atake king pusu, at malyaring reserba ing fistula nung mibigay ing batu. Pisabian ye kayabe ing transplant team mu.")),
   ]),
   ("cards", ("Related tools and guides", "Kaugnay na kasangkapan at gabay", "May kalabotan nga himan ug giya", "Kaugnay a kasangkapan at gabay"), [
     ("calc-access-flow-cardiac.html", "🫀", ("Access flow and the heart", "Daloy ng access at ang puso", "Agos sa access ug ang kasingkasing", "Daluy ning access at ing pusu"),
      ("The calculator your doctor may use for flow and cardiac output.", "Ang calculator na maaaring gamitin ng doktor para sa daloy at cardiac output.", "Ang calculator nga mahimong gamiton sa doktor para sa agos ug cardiac output.", "Ing calculator a malyaring gamitan ning doktor para king daluy at cardiac output.")),
     ("hemodialysis-access-lifeline.html", "💪", ("Your dialysis access", "Ang iyong dialysis access", "Ang imong dialysis access", "Ing dialysis access mu"),
      ("How to care for your fistula every day.", "Paano alagaan ang fistula araw-araw.", "Unsaon pag-atiman sa fistula adlaw-adlaw.", "Komusta mu aalagan ing fistula aldo-aldo.")),
   ]),
  ]},
]


def _d(en, tl, ceb, kap):
    return (en, tl, ceb, kap)


FIG_TEXT = {
 "o1": {"alt": "Overview poster: your fistula and your heart, when the lifeline works too well. Six panels: a shortcut, the heart pumps more, warning signs, check the water first, tests, it can be fixed.",
        "desc": _d("The whole guide on one page: how a fistula changes the heart's work, the warning signs, why water is checked first, and how it can be fixed.",
                   "Ang buong gabay sa isang pahina: paano binabago ng fistula ang trabaho ng puso, ang mga babala, bakit tubig muna ang tinitingnan, at paano ito naaayos.",
                   "Ang tibuok giya sa usa ka panid: giunsa pag-usab sa fistula ang trabaho sa kasingkasing, ang mga timailhan, nganong tubig una ang tan-awon, ug unsaon kini pag-ayo.",
                   "Ing sablang gabay king metung a bulung: komusta ne babaluan ning fistula ing obra ning pusu, deng babala, nung obat danum pamu ing lawan, at komusta ya ayayus."),
        "abbr": []},
 "p1": {"alt": "Infographic: how a fistula changes the heart's work. An artery joined to a vein in the arm makes a shortcut; blood returns straight to the heart, which pumps more blood each minute. Most people: the heart adjusts. A few: the heart gets tired and swollen. Upper-arm fistulas usually carry more flow.",
        "desc": _d("The shortcut sends more blood back to the heart. Most hearts adjust; a few tire.",
                   "Mas maraming dugo ang ibinabalik ng shortcut sa puso. Karamihan ng puso ay nakaaangkop; iilan ang napapagod.",
                   "Mas daghang dugo ang ibalik sa shortcut ngadto sa kasingkasing. Kadaghanan sa kasingkasing makaangay; pipila ang makapoy.",
                   "Mas dakal a dara ing ibalik ning shortcut king pusu. Kalupagan da reng pusu makaangkup; mangilan-ngilan ing mapagal."),
        "abbr": []},
 "p2": {"alt": "Infographic: tests your team may do. 1 fistula flow by ultrasound, 2 heart ultrasound (echo), 3 lung ultrasound for hidden water, 4 weight and blood pressure before and after dialysis. No single number decides; the whole picture does.",
        "desc": _d("Four painless checks, read together and often repeated after extra water is removed.",
                   "Apat na pagsusuring hindi masakit, binabasa nang magkakasama at madalas inuulit matapos tanggalin ang sobrang tubig.",
                   "Upat ka pagsusi nga dili sakit, basahon nga dungan ug kasagaran usbon human makuha ang sobra nga tubig.",
                   "Apat a pamanigaral a e masakit, babasan a pisamban at malagua lang ulitan kaibat dang ikua ing sobrang danum."),
        "abbr": []},
}
