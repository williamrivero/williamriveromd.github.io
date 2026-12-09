# -*- coding: utf-8 -*-
"""Pregnancy on dialysis: Patients & Families tab (EN / TL / CEB / KAP).

Each string tuple is (en, tl, ceb, kap). Translations are drafts for native-speaker review (TNOTE).
Numbers come only from the cited sources in refs.json, or are plain arithmetic.
"""

HERO_TAG = ("Pregnancy and Dialysis", "Pagbubuntis at Dialysis", "Pagmabdos ug Dialysis", "Pamagbuntis at Dialysis")

HERO_H1 = ("Pregnancy on Dialysis: <em>What It Takes, Week by Week</em>",
           "Pagbubuntis habang Nagda-dialysis: <em>Ano ang Kailangan, Linggo-linggo</em>",
           "Pagmabdos samtang Nag-dialysis: <em>Unsay Kinahanglan, Matag Semana</em>",
           "Pamagbuntis kabang Mag-dialysis: <em>Nanu ing Kailangan, Balang Dominggu</em>")

HERO_SUB = (
    "Having a baby while on dialysis is possible, and most pregnancies with good care now end with a living baby. It takes dialysis almost every day, more food and protein, close checks for preeclampsia, and a plan for birth in a hospital that can care for both of you.",
    "Posible ang magkaanak habang nagda-dialysis, at karamihan ng pagbubuntis na maayos ang alaga ay nagtatapos na ngayon sa buhay na sanggol. Kailangan nito ang dialysis halos araw-araw, mas maraming pagkain at protina, masusing pagbabantay sa preeclampsia, at plano ng panganganak sa ospital na kayang alagaan kayong dalawa.",
    "Posible ang pagbaton og anak samtang nag-dialysis, ug kadaghanan sa pagmabdos nga maayo ang pag-atiman karon matapos sa buhi nga bata. Kinahanglan niini ang dialysis halos adlaw-adlaw, mas daghang pagkaon ug protina, suod nga pagbantay sa preeclampsia, ug plano sa pagpanganak sa ospital nga makaatiman ninyong duha.",
    "Malyari ing mag-anak kabang mag-dialysis, at ing kayabakan a pamagbuntis a mayap ing pamag-alaga mangayari ngeni king mabiung anak. Kailangan na ing dialysis alus aldo-aldo, mas dakal a pamangan at protina, masikan a pamanbantay king preeclampsia, at plano ning pamanganak king ospital a kaya kayung alagaan a adwa.",
)

URGENT = {
    "h": ("Go to the hospital now if you are pregnant and have:", "Pumunta agad sa ospital kung buntis ka at may:", "Adto dayon sa ospital kung mabdos ka ug adunay:", "Muntá ka agad king ospital nung buntis ka at atin kang:"),
    "p": ("a severe headache, blurred vision, pain under the right ribs, a seizure, vaginal bleeding, leaking water, regular tightening of the belly before 37 weeks, or a baby who moves much less than usual.",
          "matinding sakit ng ulo, malabong paningin, sakit sa ilalim ng kanang tadyang, kombulsyon, pagdurugo sa ari, pagtagas ng tubig, regular na paninigas ng tiyan bago mag-37 linggo, o sanggol na mas kaunti ang galaw kaysa karaniwan.",
          "grabe nga sakit sa ulo, lubog nga panan-aw, sakit ilalom sa tuong gusok, kombulsyon, pagdugo sa kinatawo, pagtulo sa tubig, regular nga pagtikig sa tiyan sa wala pa ang 37 ka semana, o bata nga mas gamay ang lihok kaysa naandan.",
          "matinding sakit ning buntuk, malabung panaliwa, sakit king lalam ning wanan a tadyang, kombulsyun, pamagdaluy king ari, pamagtulu ning danum, regular a pamanigas ning atian bayu ing 37 a dominggu, o anak a mas didikit ing lakad kesa king karaniwan."),
}

CALL = {
    "h": ("Call your dialysis unit today if:", "Tawagan ang iyong dialysis unit ngayong araw kung:", "Tawagi ang imong dialysis unit karong adlawa kung:", "Tawagan me ing dialysis unit mu ngeni nang aldo nung:"),
    "p": ("you are on dialysis and think you might be pregnant, even if your periods are irregular. The dialysis plan has to change within days, and some medicines must stop.",
          "nagda-dialysis ka at sa tingin mo ay baka buntis ka, kahit hindi regular ang regla mo. Kailangang magbago ang plano ng dialysis sa loob ng ilang araw, at may mga gamot na dapat ihinto.",
          "nag-dialysis ka ug sa imong hunahuna basin mabdos ka, bisan dili regular ang imong regla. Kinahanglan mausab ang plano sa dialysis sulod sa pipila ka adlaw, ug adunay mga tambal nga kinahanglan ihunong.",
          "mag-dialysis ka at isip mu baka buntis ka, uli man e regular ing regla mu. Kailangan magbayu ing plano ning dialysis king lalam ning pilan a aldo, at atin gamut a dapat itigil."),
}

ONE_MINUTE = {
    "h": ("The one-minute answer", "Ang sagot sa isang minuto", "Ang tubag sa usa ka minuto", "Ing sagot king metung a minutu"),
    "items": [
        ("Pregnancy on dialysis is possible. With intensive care, most pregnancies end with a living baby, but the baby is almost always born early.",
         "Posible ang pagbubuntis habang nagda-dialysis. Sa masinsinang alaga, karamihan ay nagtatapos sa buhay na sanggol, pero halos palaging maagang ipinapanganak ang sanggol.",
         "Posible ang pagmabdos samtang nag-dialysis. Sa suod nga pag-atiman, kadaghanan matapos sa buhi nga bata, apan halos kanunay sayo ipanganak ang bata.",
         "Malyari ing pamagbuntis kabang mag-dialysis. King masikan a pamag-alaga, ing kayabakan mangayari king mabiung anak, oneng alus kapilan man masanting yang mibait ing anak."),
        ("Dialysis goes up to almost every day, more than 36 hours a week, because waste in your blood reaches the baby.",
         "Tumataas ang dialysis sa halos araw-araw, higit 36 oras kada linggo, dahil umaabot sa sanggol ang dumi sa iyong dugo.",
         "Mosaka ang dialysis ngadto sa halos adlaw-adlaw, labaw sa 36 ka oras matag semana, kay moabot sa bata ang hugaw sa imong dugo.",
         "Tumas ing dialysis anggang alus aldo-aldo, mayigit 36 oras king balang dominggu, uling datang king anak ing dinat king dayat mu."),
        ("The kidney diet is loosened: you need more protein and food, folic acid 5 mg, and a daily low-dose aspirin your doctor will prescribe.",
         "Niluluwagan ang kidney diet: kailangan mo ng mas maraming protina at pagkain, folic acid 5 mg, at aspirin na mababang dosis araw-araw na irereseta ng doktor.",
         "Luagan ang kidney diet: kinahanglan nimo ang mas daghang protina ug pagkaon, folic acid 5 mg, ug aspirin nga ubos nga dosis adlaw-adlaw nga ireseta sa doktor.",
         "Luluagan ing kidney diet: kailangan mu ing mas dakal a protina at pamangan, folic acid 5 mg, at aspirin a mababang dosis aldo-aldo a ireseta ning doktor."),
        ("PhilHealth (the national health insurer) covers 156 sessions a year, which is not enough for a pregnancy. Ask for the social worker on the day you find out.",
         "Sinasagot ng PhilHealth (ang pambansang health insurer) ang 156 na sesyon kada taon, na hindi sapat para sa pagbubuntis. Hanapin ang social worker sa araw na malaman mo.",
         "Gisagot sa PhilHealth (ang nasyonal nga health insurer) ang 156 ka sesyon matag tuig, nga dili igo para sa pagmabdos. Pangitaa ang social worker sa adlaw nga imong mahibaloan.",
         "Sasagutan ning PhilHealth (ing pambansang health insurer) ing 156 a sesyun king balang banwa, a e sapat para king pamagbuntis. Pakiusapan me ing social worker king aldo a abalu mu."),
    ],
}

TNOTE = ("",
         "Paalala: draft pa ang salin na ito at hinihintay ang pagsusuri ng katutubong tagapagsalita. Ang Ingles na bersyon ang sinuri.",
         "Pahinumdom: draft pa kini nga hubad ug naghulat sa pagsusi sa lumad nga mamumulong. Ang Ingles nga bersyon ang nasusi.",
         "Paalala: draft pa ing salin a iti at manaya king pamanigaral ning katutubung manyalita. Ing Ingles a bersyun ing linawe.")

# Block kinds: ("p", t) · ("intro", t) · ("ul", [t]) · ("alert", color, icon, h t, p t) · ("fig", id) · ("key", t)
#              ("table", [head t], [[cell t]]) · ("cards", label t, [(href, icon, title t, desc t)]) · ("faq", [(q t, a t)]) · ("qlist", [t])
SECTIONS = [
 {"id": "p-possible", "pill": "It Is Possible",
  "tag": ("Where to Start", "Saan Magsisimula", "Asa Magsugod", "Nukarin Megumpisa"),
  "h2": ("Yes, it is possible, and here is the honest picture", "Oo, posible ito, at narito ang tapat na larawan", "Oo, posible kini, ug ania ang tinuod nga hulagway", "Wa, malyari ya, at oyni ing tapat a larawan"),
  "blocks": [
   ("intro", ("Fifty years ago, doctors told women on dialysis not to get pregnant. That has changed. Better dialysis and better care for premature babies mean that, in experienced centers, <strong>most pregnancies on dialysis now end with a living baby</strong>.",
              "Limampung taon na ang nakalipas, sinasabi ng mga doktor sa mga babaeng nagda-dialysis na huwag magbuntis. Nagbago na iyon. Dahil sa mas mahusay na dialysis at mas mahusay na alaga sa mga sanggol na kulang sa buwan, sa mga sentrong may karanasan, <strong>karamihan ng pagbubuntis sa dialysis ay nagtatapos na ngayon sa buhay na sanggol</strong>.",
              "Kalim-an ka tuig na ang milabay, giingnan sa mga doktor ang mga babaye nga nag-dialysis nga ayaw pagmabdos. Nausab na kana. Tungod sa mas maayong dialysis ug mas maayong pag-atiman sa mga bata nga kulang sa bulan, sa mga sentro nga may kasinatian, <strong>kadaghanan sa pagmabdos sa dialysis karon matapos sa buhi nga bata</strong>.",
              "Limampulung banwa na ing milabas, ibabalang da reng doktor kareng babai a mag-dialysis a e la mamagbuntis. Mibayu ne iyan. Uli ning mas mayap a dialysis at mas mayap a pamag-alaga kareng anak a kulang king bulan, kareng sentru a atin karanasan, <strong>ing kayabakan a pamagbuntis king dialysis mangayari ngeni king mabiung anak</strong>.")),
   ("p", ("It is still a high-risk pregnancy. Almost every baby is born early, often around 32 to 36 weeks, and many need a stay in the neonatal intensive care unit. The mother has a higher chance of preeclampsia, and the baby a higher chance of being small. Knowing this is not meant to scare you; it is what lets you and your team plan.",
          "Mataas pa rin ang panganib ng pagbubuntis na ito. Halos lahat ng sanggol ay maagang ipinapanganak, kadalasan mga 32 hanggang 36 na linggo, at marami ang kailangang manatili sa neonatal intensive care unit. Mas mataas ang tsansa ng ina na magka-preeclampsia, at ng sanggol na maging maliit. Hindi ito para takutin ka; ito ang nagpapahintulot sa iyo at sa team mo na magplano.",
          "Taas gihapon ang peligro niini nga pagmabdos. Halos tanang bata sayo ipanganak, kasagaran mga 32 hangtod 36 ka semana, ug daghan ang kinahanglan magpabilin sa neonatal intensive care unit. Mas taas ang tsansa sa inahan nga magka-preeclampsia, ug sa bata nga mahimong gamay. Dili kini aron hadlokon ka; kini ang makatabang nimo ug sa imong team sa pagplano.",
          "Matas ya pa murin ing panganib ning pamagbuntis a iti. Alus ngan a anak masanting lang mibait, kadalasan mgá 32 anggang 36 a dominggu, at dakal ing kailangan manatili king neonatal intensive care unit. Mas matas ing tsansa ning indu a magka-preeclampsia, at ning anak a maging malati. E iti para takutan da ka; iti ing paintulot keka at king team mu a magplano.")),
   ("key", ("The decision is yours. Your team's job is to give you the facts and then help you do it as safely as possible.",
            "Iyo ang desisyon. Ang trabaho ng team mo ay ibigay sa iyo ang mga katotohanan at tulungan kang gawin ito nang pinakaligtas.",
            "Imo ang desisyon. Ang trabaho sa imong team mao ang paghatag nimo sa mga kamatuoran ug pagtabang nimo nga buhaton kini sa labing luwas nga paagi.",
            "Keka ing desisyun. Ing obra ning team mu ya ing ibie keka ing tutu at saupan daka a gawan iti king pekaligtas a paralan.")),
  ]},

 {"id": "p-before", "pill": "Before You Try",
  "tag": ("Planning", "Pagpaplano", "Pagplano", "Pamagplanu"),
  "h2": ("Before you try: plan with your team", "Bago sumubok: magplano kasama ang team mo", "Sa dili pa mosulay: pagplano uban sa imong team", "Bayu ka sumubok: magplanu kayabe ing team mu"),
  "blocks": [
   ("ul", [
     ("<strong>Tell your nephrologist you are thinking about a baby.</strong> Ask whether a transplant first is realistic for you; pregnancy after a good transplant usually goes better.",
      "<strong>Sabihin sa nephrologist mo na iniisip mong magkaanak.</strong> Itanong kung makatotohanan para sa iyo ang transplant muna; kadalasan mas maayos ang pagbubuntis pagkatapos ng maayos na transplant.",
      "<strong>Sultihi ang imong nephrologist nga naghunahuna ka nga mobaton og anak.</strong> Pangutan-a kung realistiko para nimo ang transplant una; kasagaran mas maayo ang pagmabdos human sa maayong transplant.",
      "<strong>Sabian me ing nephrologist mu a isipan mung mag-anak.</strong> Kutnan me nung makatotohanan keka ing transplant pamuna; kadalasan mas mayap ing pamagbuntis kaibat ning mayap a transplant."),
     ("<strong>Start folic acid 5 mg a day</strong> before trying. Dialysis washes it out, and the baby needs it in the first weeks.",
      "<strong>Magsimula ng folic acid 5 mg araw-araw</strong> bago sumubok. Hinuhugasan ito ng dialysis, at kailangan ito ng sanggol sa mga unang linggo.",
      "<strong>Sugdi ang folic acid 5 mg adlaw-adlaw</strong> sa dili pa mosulay. Hugasan kini sa dialysis, ug kinahanglan kini sa bata sa unang mga semana.",
      "<strong>Megumpisa kang folic acid 5 mg aldo-aldo</strong> bayu ka sumubok. Uugasan ne ning dialysis, at kailangan ne ning anak kareng mumunang dominggu."),
     ("<strong>Review every medicine.</strong> Some blood pressure and kidney medicines (losartan and other \"-sartan\" or \"-pril\" medicines, spironolactone, dapagliflozin or empagliflozin) and some phosphorus medicines must stop as soon as you are pregnant.",
      "<strong>Suriin ang bawat gamot.</strong> May mga gamot sa presyon at bato (losartan at iba pang gamot na \"-sartan\" o \"-pril\", spironolactone, dapagliflozin o empagliflozin) at ilang gamot sa phosphorus na dapat ihinto agad kapag buntis ka.",
      "<strong>Susiha ang matag tambal.</strong> Adunay mga tambal sa presyon ug kidney (losartan ug uban pang tambal nga \"-sartan\" o \"-pril\", spironolactone, dapagliflozin o empagliflozin) ug pipila ka tambal sa phosphorus nga kinahanglan ihunong dayon kung mabdos ka.",
      "<strong>Suririn me ing balang gamut.</strong> Atin gamut king presyun at batu (losartan at aliwang gamut a \"-sartan\" o \"-pril\", spironolactone, dapagliflozin o empagliflozin) at pilan a gamut king phosphorus a dapat itigil agad nung buntis ka."),
     ("<strong>Get other conditions under control:</strong> diabetes with glycated hemoglobin (HbA1c) below 7% and an eye check; lupus quiet for at least 6 months on pregnancy-safe medicines.",
      "<strong>Kontrolin ang ibang kondisyon:</strong> diabetes na may glycated hemoglobin (HbA1c) na mas mababa sa 7% at pagsusuri ng mata; lupus na tahimik nang hindi bababa sa 6 na buwan sa mga gamot na ligtas sa pagbubuntis.",
      "<strong>Kontrolaha ang ubang kondisyon:</strong> diabetes nga ang glycated hemoglobin (HbA1c) ubos sa 7% ug pagsusi sa mata; lupus nga hilom sulod sa labing menos 6 ka bulan sa mga tambal nga luwas sa pagmabdos.",
      "<strong>Kontrolan me ing aliwang kundisyun:</strong> diabetes a ing glycated hemoglobin (HbA1c) mababa king 7% at pamanyuri king mata; lupus a tahimik kalabas ning e bababa king 6 a bulan kareng gamut a ligtas king pamagbuntis."),
     ("<strong>Not planning a baby? Use contraception.</strong> Periods on dialysis are often irregular or absent, but pregnancy can still happen.",
      "<strong>Hindi nagpaplanong magkaanak? Gumamit ng contraception.</strong> Kadalasang hindi regular o wala ang regla sa dialysis, pero puwede pa ring mabuntis.",
      "<strong>Dili nagplano nga mobaton og anak? Gamit og contraception.</strong> Kasagaran dili regular o wala ang regla sa dialysis, apan mahimo gihapon nga mamabdos.",
      "<strong>E magplanung mag-anak? Gumamit kang contraception.</strong> Kadalasan e regular o ala ing regla king dialysis, oneng malyari ka pa murin a mabuntis."),
   ]),
  ]},

 {"id": "p-test", "pill": "Is It a Pregnancy?",
  "tag": ("The First Week", "Ang Unang Linggo", "Ang Unang Semana", "Ing Mumunang Dominggu"),
  "h2": ("Is it really a pregnancy? Why the usual tests can mislead", "Talaga bang buntis? Bakit nakakalito ang karaniwang test", "Mabdos ba gyud? Nganong makalibog ang naandang test", "Buntis ku ba talaga? Bakit makalitu ing karaniwang test"),
  "blocks": [
   ("p", ("A home urine test may not work if you pass little urine. The blood pregnancy hormone (hCG) can be raised in some women on dialysis who are <em>not</em> pregnant, because the kidneys normally clear it. So your team will repeat the blood test after two days to see whether it is rising fast, and do an ultrasound to see the pregnancy sac.",
          "Maaaring hindi gumana ang urine test sa bahay kung kaunti ang ihi mo. Ang hormone ng pagbubuntis sa dugo (hCG) ay maaaring mataas sa ilang babaeng nagda-dialysis na <em>hindi</em> buntis, dahil karaniwan itong inaalis ng bato. Kaya uulitin ng team mo ang blood test pagkalipas ng dalawang araw para makita kung mabilis itong tumataas, at magpapa-ultrasound para makita ang pregnancy sac.",
          "Basin dili molihok ang urine test sa balay kung gamay ra ang imong ihi. Ang hormone sa pagmabdos sa dugo (hCG) mahimong taas sa pipila ka babaye nga nag-dialysis nga <em>dili</em> mabdos, kay kasagaran kini gikuha sa kidney. Busa usbon sa imong team ang blood test human sa duha ka adlaw aron makita kung paspas kini nga mosaka, ug mag-ultrasound aron makita ang pregnancy sac.",
          "Malyari yang e gumana ing urine test king bale nung didikit ing imi mu. Ing hormone ning pamagbuntis king dayat (hCG) malyari yang matas kareng pilan a babai a mag-dialysis a <em>e</em> buntis, uling karaniwan ilako ne ning batu. Kanita, ulitan ning team mu ing blood test kaibat ning adwang aldo ban akit nung bigla yang tumatas, at mag-ultrasound ban akit ing pregnancy sac.")),
   ("alert", "teal", "💡", ("Once it is confirmed", "Kapag nakumpirma na", "Kung makumpirma na", "Nung makumpirma ne"),
    ("You will be taken off the transplant waiting list for now, start pregnancy vaccines and checks like any mother, and your dialysis will change within days.",
     "Pansamantala kang aalisin sa transplant waiting list, magsisimula ng mga bakuna at pagsusuri sa pagbubuntis tulad ng ibang ina, at magbabago ang dialysis mo sa loob ng ilang araw.",
     "Temporaryo kang tangtangon sa transplant waiting list, magsugod sa mga bakuna ug pagsusi sa pagmabdos sama sa ubang inahan, ug mausab ang imong dialysis sulod sa pipila ka adlaw.",
     "Pansamantala dakang ilako king transplant waiting list, megumpisa kang bakuna at pamanyuri king pamagbuntis antimo king aliwang indu, at mibayu ing dialysis mu king lalam ning pilan a aldo.")),
  ]},

 {"id": "p-dialysis", "pill": "Almost Daily Dialysis",
  "tag": ("Dialysis", "Dialysis", "Dialysis", "Dialysis"),
  "h2": ("More dialysis, almost every day", "Mas maraming dialysis, halos araw-araw", "Mas daghang dialysis, halos adlaw-adlaw", "Mas dakal a dialysis, alus aldo-aldo"),
  "blocks": [
   ("p", ("Waste in your blood, especially urea, passes through the placenta to the baby. With three sessions a week it rises high between sessions. Studies show that the more hours of dialysis a week, the more babies are born alive and the longer they stay in the womb: about 48 of 100 with 20 hours or less, about 85 of 100 with more than 36 hours.",
          "Ang dumi sa dugo mo, lalo na ang urea, ay dumaraan sa inunan papunta sa sanggol. Sa tatlong sesyon kada linggo, tumataas ito nang husto sa pagitan ng mga sesyon. Ipinapakita ng mga pag-aaral na habang dumarami ang oras ng dialysis kada linggo, mas maraming sanggol ang ipinapanganak nang buhay at mas matagal sila sa sinapupunan: mga 48 sa 100 sa 20 oras o mas kaunti, mga 85 sa 100 sa higit 36 oras.",
          "Ang hugaw sa imong dugo, ilabina ang urea, moagi sa inunan paingon sa bata. Sa tulo ka sesyon matag semana, mosaka kini pag-ayo sa gintang sa mga sesyon. Gipakita sa mga pagtuon nga samtang modaghan ang oras sa dialysis matag semana, mas daghang bata ang matawo nga buhi ug mas dugay sila sa tiyan: mga 48 sa 100 sa 20 ka oras o mas gamay, mga 85 sa 100 sa labaw sa 36 ka oras.",
          "Ing dinat king dayat mu, lalu na ing urea, lalabas king inunan papunta king anak. King atlung sesyun king balang dominggu, tumas ya nang malaus king pagitan da reng sesyun. Pakit da reng pag-aral a kabang dadakal ing oras ning dialysis king balang dominggu, mas dakal a anak ing mibait a mabie at mas maluat la king atian: mgá 48 king 100 king 20 oras o kulang, mgá 85 king 100 king mayigit 36 oras.")),
   ("table", [("What changes", "Ano ang nagbabago", "Unsay mausab", "Nanu ing mibayu"), ("Target", "Target", "Target", "Target")], [
     [("Hours of dialysis", "Oras ng dialysis", "Oras sa dialysis", "Oras ning dialysis"), ("More than 36 a week, often 6 sessions of about 6 hours", "Higit 36 kada linggo, kadalasan 6 na sesyon na mga 6 na oras", "Labaw sa 36 matag semana, kasagaran 6 ka sesyon nga mga 6 ka oras", "Mayigit 36 king balang dominggu, kadalasan 6 a sesyun a mgá 6 oras")],
     [("Blood urea nitrogen (BUN) before dialysis", "BUN bago mag-dialysis", "BUN sa dili pa mag-dialysis", "BUN bayu ing dialysis"), ("Below 35 mg/dL", "Mas mababa sa 35 mg/dL", "Ubos sa 35 mg/dL", "Mababa king 35 mg/dL")],
     [("Your target (dry) weight", "Target (dry) weight mo", "Imong target (dry) weight", "Target (dry) weight mu"), ("Goes up about 0.3 to 0.5 kg a week from the second trimester", "Tumataas nang mga 0.3 hanggang 0.5 kg kada linggo mula sa ikalawang trimester", "Mosaka mga 0.3 hangtod 0.5 kg matag semana gikan sa ikaduhang trimester", "Tumas ya mgá 0.3 anggang 0.5 kg king balang dominggu manibat king pangadwang trimester")],
     [("Blood pressure after dialysis", "Presyon pagkatapos ng dialysis", "Presyon human sa dialysis", "Presyun kaibat ning dialysis"), ("Below 140/90, without dropping too low during dialysis", "Mas mababa sa 140/90, nang hindi masyadong bumababa habang nagda-dialysis", "Ubos sa 140/90, nga dili kaayo mous-os samtang nag-dialysis", "Mababa king 140/90, a e masyadong manaba kabang mag-dialysis")],
   ]),
   ("p", ("Because fluid is removed over more sessions, each one is gentler: less cramping, fewer drops in blood pressure, and better blood flow to the baby. The dialysis fluid (bath) is also changed to suit pregnancy.",
          "Dahil inaalis ang likido sa mas maraming sesyon, mas banayad ang bawat isa: mas kaunting pulikat, mas kaunting pagbagsak ng presyon, at mas maayos na daloy ng dugo sa sanggol. Binabago rin ang dialysis fluid (bath) para sa pagbubuntis.",
          "Kay gikuha ang likido sa mas daghang sesyon, mas hinay ang matag usa: mas gamay nga kalambre, mas gamay nga pag-us-os sa presyon, ug mas maayong agos sa dugo paingon sa bata. Usbon usab ang dialysis fluid (bath) aron mohaum sa pagmabdos.",
          "Uling ilako ing likidu king mas dakal a sesyun, mas mahinahun ing balang metung: mas didikit a pulikat, mas didikit a pamanaba ning presyun, at mas mayap a daluy ning dayat papunta king anak. Babayuan mu rin ing dialysis fluid (bath) para king pamagbuntis.")),
   ("p", ("<strong>On peritoneal dialysis (PD)?</strong> You can often continue at first with smaller fills and more exchanges, but as the belly grows most women need some or all of their dialysis on hemodialysis.",
          "<strong>Nasa peritoneal dialysis (PD)?</strong> Kadalasan puwede kang magpatuloy sa simula na may mas kaunting fill at mas maraming exchange, pero habang lumalaki ang tiyan, karamihan ng babae ay kailangang mag-hemodialysis sa bahagi o lahat ng dialysis nila.",
          "<strong>Naa sa peritoneal dialysis (PD)?</strong> Kasagaran makapadayon ka sa sinugdanan nga may mas gamay nga fill ug mas daghang exchange, apan samtang modako ang tiyan, kadaghanan sa babaye kinahanglan mag-hemodialysis sa bahin o tanan nilang dialysis.",
          "<strong>Atiu ka king peritoneal dialysis (PD)?</strong> Kadalasan malyari kang tuluy king umpisa a atin mas didikit a fill at mas dakal a exchange, oneng kabang dadagul ing atian, ing kayabakan a babai kailangan dang mag-hemodialysis king bage o ngan ning dialysis da.")),
   ("alert", "amber", "₱", ("Funding: start the plan on day one", "Pondo: simulan ang plano sa unang araw", "Pundo: sugdi ang plano sa unang adlaw", "Pundu: umpisan ing plano king mumunang aldo"),
    ("PhilHealth covers up to 156 hemodialysis sessions a year, enough for three a week. Near-daily dialysis for a pregnancy needs more than that. Ask your unit's social worker the same day about Malasakit Center, the Philippine Charity Sweepstakes Office (PCSO), your local government and charity slots.",
     "Sinasagot ng PhilHealth ang hanggang 156 na sesyon ng hemodialysis kada taon, sapat para sa tatlo kada linggo. Mas marami pa ang kailangan ng halos araw-araw na dialysis sa pagbubuntis. Tanungin agad ang social worker ng unit tungkol sa Malasakit Center, Philippine Charity Sweepstakes Office (PCSO), lokal na pamahalaan at mga charity slot.",
     "Gisagot sa PhilHealth hangtod 156 ka sesyon sa hemodialysis matag tuig, igo para sa tulo matag semana. Mas daghan pa ang kinahanglan sa halos adlaw-adlaw nga dialysis sa pagmabdos. Pangutan-a dayon ang social worker sa unit bahin sa Malasakit Center, Philippine Charity Sweepstakes Office (PCSO), lokal nga gobyerno ug mga charity slot.",
     "Sasagutan ning PhilHealth anggang 156 a sesyun ning hemodialysis king balang banwa, sapat para king atlu king balang dominggu. Mas dakal pa ing kailangan ning alus aldo-aldo a dialysis king pamagbuntis. Kutnan me agad ing social worker ning unit tungkul king Malasakit Center, Philippine Charity Sweepstakes Office (PCSO), lokal a gobyernu at deng charity slot.")),
  ]},

 {"id": "p-body", "pill": "Blood, Pressure, Food",
  "tag": ("Your Body", "Ang Iyong Katawan", "Ang Imong Lawas", "Ing Katawan Mu"),
  "h2": ("Blood count, blood pressure and food", "Bilang ng dugo, presyon at pagkain", "Ihap sa dugo, presyon ug pagkaon", "Bilang ning dayat, presyun at pamangan"),
  "blocks": [
   ("ul", [
     ("<strong>Anemia.</strong> Pregnancy dilutes the blood. Your team aims for hemoglobin of 100 to 110 g/L (10 to 11 g/dL), usually by about doubling your erythropoietin (EPO) injection and giving iron through the vein. They avoid blood transfusion when they can, because it can make antibodies that make a future transplant harder.",
      "<strong>Anemia.</strong> Pinalalabnaw ng pagbubuntis ang dugo. Target ng team mo ang hemoglobin na 100 hanggang 110 g/L (10 hanggang 11 g/dL), kadalasan sa pagdodoble ng erythropoietin (EPO) injection at pagbibigay ng iron sa ugat. Iniiwasan nila ang blood transfusion hangga't maaari, dahil maaari itong gumawa ng antibodies na nagpapahirap sa susunod na transplant.",
      "<strong>Anemia.</strong> Palabnawon sa pagmabdos ang dugo. Target sa imong team ang hemoglobin nga 100 hangtod 110 g/L (10 hangtod 11 g/dL), kasagaran pinaagi sa pagdoble sa erythropoietin (EPO) injection ug paghatag og iron sa ugat. Likayan nila ang blood transfusion kutob sa mahimo, kay makahimo kini og antibodies nga makapalisod sa umaabot nga transplant.",
      "<strong>Anemia.</strong> Pasalabnawan ning pamagbuntis ing dayat. Target ning team mu ing hemoglobin a 100 anggang 110 g/L (10 anggang 11 g/dL), kadalasan king pamagdoble ning erythropoietin (EPO) injection at pamaniwe iron king ugat. Ilikuan da ing blood transfusion angga't malyari, uling malyari yang gawang antibodies a pamagirap king susunod a transplant."),
     ("<strong>Blood pressure.</strong> Safe medicines include labetalol, nifedipine and methyldopa. The goal is below 140/90 after dialysis.",
      "<strong>Presyon.</strong> Kabilang sa ligtas na gamot ang labetalol, nifedipine at methyldopa. Ang layunin ay mas mababa sa 140/90 pagkatapos ng dialysis.",
      "<strong>Presyon.</strong> Apil sa luwas nga tambal ang labetalol, nifedipine ug methyldopa. Ang tumong mao ang ubos sa 140/90 human sa dialysis.",
      "<strong>Presyun.</strong> Kayabe kareng ligtas a gamut ing labetalol, nifedipine at methyldopa. Ing layunin ya ing mababa king 140/90 kaibat ning dialysis."),
     ("<strong>Low-dose aspirin.</strong> Usually started by the end of the third month and taken until 36 weeks, to lower the chance of early preeclampsia. Take it only as your doctor prescribes.",
      "<strong>Aspirin na mababang dosis.</strong> Karaniwang sinisimulan bago matapos ang ikatlong buwan at iniinom hanggang 36 na linggo, para mapababa ang tsansa ng maagang preeclampsia. Inumin lamang ayon sa reseta ng doktor.",
      "<strong>Aspirin nga ubos nga dosis.</strong> Kasagaran sugdan sa dili pa matapos ang ikatulong bulan ug imnon hangtod 36 ka semana, aron mapaubos ang tsansa sa sayo nga preeclampsia. Imna lamang sumala sa reseta sa doktor.",
      "<strong>Aspirin a mababang dosis.</strong> Karaniwan umpisan bayu ya mayari ing pangatlung bulan at inuman anggang 36 a dominggu, ban manaba ing tsansa ning masanting a preeclampsia. Inuman mu mu agpang king reseta ning doktor."),
     ("<strong>Food: the kidney diet is loosened.</strong> Eat more protein (about 1.5 to 1.8 g per kg a day; eggs, fish, chicken), enough rice and energy, and about 300 to 400 extra calories a day from the fourth month. Keep taking folic acid and the vitamins your team gives. Phosphorus binders often stop because daily dialysis removes it.",
      "<strong>Pagkain: niluluwagan ang kidney diet.</strong> Kumain ng mas maraming protina (mga 1.5 hanggang 1.8 g kada kg araw-araw; itlog, isda, manok), sapat na kanin at enerhiya, at mga 300 hanggang 400 dagdag na calorie araw-araw mula sa ikaapat na buwan. Ituloy ang folic acid at mga bitaminang ibinibigay ng team. Kadalasang itinitigil ang phosphorus binder dahil inaalis ito ng araw-araw na dialysis.",
      "<strong>Pagkaon: luagan ang kidney diet.</strong> Pagkaon og mas daghang protina (mga 1.5 hangtod 1.8 g matag kg adlaw-adlaw; itlog, isda, manok), igo nga kan-on ug enerhiya, ug mga 300 hangtod 400 nga dugang calorie adlaw-adlaw gikan sa ikaupat nga bulan. Padayona ang folic acid ug mga bitamina nga gihatag sa team. Kasagaran ihunong ang phosphorus binder kay gikuha kini sa adlaw-adlaw nga dialysis.",
      "<strong>Pamangan: luluagan ing kidney diet.</strong> Mangan kang mas dakal a protina (mgá 1.5 anggang 1.8 g king balang kg aldo-aldo; ebun, asan, manuk), sapat a nasi at enerhiya, at mgá 300 anggang 400 a dagdag a calorie aldo-aldo manibat king pangapat a bulan. Ituluy me ing folic acid at deng bitamina a ibie ning team. Kadalasan itigil ing phosphorus binder uling ilako ne ning aldo-aldo a dialysis."),
   ]),
  ]},

 {"id": "p-preeclampsia", "pill": "Preeclampsia",
  "tag": ("Warning Signs", "Mga Babala", "Mga Pasidaan", "Deng Babala"),
  "h2": ("Preeclampsia: harder to spot on dialysis", "Preeclampsia: mas mahirap mapansin sa dialysis", "Preeclampsia: mas lisod mamatikdan sa dialysis", "Preeclampsia: mas mirap apansinan king dialysis"),
  "blocks": [
   ("p", ("Preeclampsia is a problem of the placenta that raises blood pressure and can harm the mother's liver, brain and blood, and the baby. Most women on dialysis already have high blood pressure and protein in the urine, so the usual signs do not help. Your team will watch your blood counts, liver tests and ultrasound scans of the baby's growth and blood flow, and may use a special blood test (sFlt-1/PlGF).",
          "Ang preeclampsia ay problema ng inunan na nagpapataas ng presyon at maaaring makapinsala sa atay, utak at dugo ng ina, at sa sanggol. Karamihan ng babaeng nagda-dialysis ay mayroon nang mataas na presyon at protina sa ihi, kaya hindi nakakatulong ang karaniwang palatandaan. Babantayan ng team mo ang bilang ng dugo, liver test at ultrasound ng paglaki at daloy ng dugo ng sanggol, at maaaring gumamit ng espesyal na blood test (sFlt-1/PlGF).",
          "Ang preeclampsia problema sa inunan nga mopataas sa presyon ug makadaot sa atay, utok ug dugo sa inahan, ug sa bata. Kadaghanan sa babaye nga nag-dialysis aduna nay taas nga presyon ug protina sa ihi, busa dili makatabang ang naandang timailhan. Bantayan sa imong team ang ihap sa dugo, liver test ug ultrasound sa pagtubo ug agos sa dugo sa bata, ug basin mogamit og espesyal nga blood test (sFlt-1/PlGF).",
          "Ing preeclampsia problema ya ning inunan a papatas king presyun at malyari yang makasira king ati, utak at dayat ning indu, at king anak. Ing kayabakan a babai a mag-dialysis atin nang matas a presyun at protina king imi, kanita e makasaup ing karaniwang tanda. Bantayan ning team mu ing bilang ning dayat, liver test at ultrasound ning pamagdagul at daluy ning dayat ning anak, at malyari lang gumamit espesyal a blood test (sFlt-1/PlGF).")),
   ("alert", "red", "⛔", ("Do not wait for the next session if you have:", "Huwag nang hintayin ang susunod na sesyon kung may:", "Ayaw na hulata ang sunod nga sesyon kung adunay:", "E mu na panayan ing susunod a sesyun nung atin kang:"),
    ("a severe headache, blurred vision or flashing lights, pain under the right ribs or in the upper belly, sudden swelling of the face, or a baby moving less.",
     "matinding sakit ng ulo, malabong paningin o kumikislap na ilaw, sakit sa ilalim ng kanang tadyang o itaas na tiyan, biglang pamamaga ng mukha, o sanggol na mas kaunti ang galaw.",
     "grabe nga sakit sa ulo, lubog nga panan-aw o nagkidlap nga suga, sakit ilalom sa tuong gusok o ibabaw nga tiyan, kalit nga paghubag sa nawong, o bata nga mas gamay ang lihok.",
     "matinding sakit ning buntuk, malabung panaliwa o kikislap a sulu, sakit king lalam ning wanan a tadyang o babo ning atian, biglang pamamaga ning lupa, o anak a mas didikit ing lakad.")),
  ]},

 {"id": "p-birth", "pill": "Birth & After",
  "tag": ("Birth and After", "Panganganak at Pagkatapos", "Pagpanganak ug Human", "Pamanganak at Kaibat"),
  "h2": ("Birth, and the months after", "Panganganak, at ang mga buwan pagkatapos", "Pagpanganak, ug ang mga bulan human", "Pamanganak, at deng bulan kaibat"),
  "blocks": [
   ("ul", [
     ("Plan to give birth in a hospital with a perinatologist, a neonatal intensive care unit and dialysis. Choose it before 24 weeks.",
      "Magplanong manganak sa ospital na may perinatologist, neonatal intensive care unit at dialysis. Piliin ito bago mag-24 na linggo.",
      "Pagplano nga manganak sa ospital nga may perinatologist, neonatal intensive care unit ug dialysis. Pilia kini sa dili pa ang 24 ka semana.",
      "Magplanu kang manganak king ospital a atin perinatologist, neonatal intensive care unit at dialysis. Pilinan me bayu ing 24 a dominggu."),
     ("If all goes well, birth is often planned around 37 weeks, but many babies come earlier. Normal birth is possible; cesarean is done for the usual reasons.",
      "Kung maayos ang lahat, kadalasang pinaplano ang panganganak sa mga 37 linggo, pero maraming sanggol ang mas maagang dumarating. Posible ang normal na panganganak; ginagawa ang cesarean sa karaniwang dahilan.",
      "Kung maayo ang tanan, kasagaran giplano ang pagpanganak sa mga 37 ka semana, apan daghang bata ang mas sayo moabot. Posible ang normal nga pagpanganak; buhaton ang cesarean sa naandang rason.",
      "Nung mayap ing sablang bage, kadalasan planuan ing pamanganak king mgá 37 a dominggu, oneng dakal a anak ing mas masanting a datang. Malyari ing normal a pamanganak; gawan ing cesarean king karaniwang sangkan."),
     ("After birth, dialysis goes back toward your usual schedule, with frequent checks of weight and blood pressure. Breastfeeding is encouraged; ask which of your medicines are safe.",
      "Pagkatapos manganak, babalik ang dialysis sa karaniwang iskedyul mo, na may madalas na pagsusuri ng timbang at presyon. Hinihikayat ang pagpapasuso; itanong kung alin sa mga gamot mo ang ligtas.",
      "Human manganak, mobalik ang dialysis sa imong naandang iskedyul, nga may kanunay nga pagsusi sa timbang ug presyon. Giawhag ang pagpasuso; pangutan-a kung hain sa imong mga tambal ang luwas.",
      "Kaibat manganak, mibalik ing dialysis king karaniwang iskedyul mu, a atin malagua a pamanyuri king timbang at presyun. Pakisabian ing pamagpasusu; kutnan me nung nanu kareng gamut mu ing ligtas."),
     ("Use contraception without estrogen until you decide about another pregnancy, and ask to be put back on the transplant list.",
      "Gumamit ng contraception na walang estrogen hanggang magdesisyon ka tungkol sa isa pang pagbubuntis, at hilinging maibalik ka sa transplant list.",
      "Gamit og contraception nga walay estrogen hangtod modesisyon ka bahin sa laing pagmabdos, ug hangyoa nga ibalik ka sa transplant list.",
      "Gumamit kang contraception a alang estrogen anggang magdesisyun ka tungkul king aliwang pamagbuntis, at pakiusapan meng ibalik da ka king transplant list."),
   ]),
  ]},

 {"id": "p-faq", "pill": "Questions",
  "tag": ("Common Questions", "Mga Karaniwang Tanong", "Kasagarang mga Pangutana", "Deng Karaniwang Kutang"),
  "h2": ("Questions women and families ask", "Mga tanong ng kababaihan at pamilya", "Mga pangutana sa kababayen-an ug pamilya", "Deng kutang da reng babai at pamilya"),
  "blocks": [
   ("faq", [
     (("Will dialysis hurt the baby?", "Masasaktan ba ng dialysis ang sanggol?", "Masakitan ba sa dialysis ang bata?", "Masaktan ne ba ning dialysis ing anak?"),
      ("No. Dialysis protects the baby by keeping waste low. The bigger risk is too little dialysis. Gentle fluid removal also protects blood flow to the placenta.",
       "Hindi. Pinoprotektahan ng dialysis ang sanggol sa pagpapanatiling mababa ng dumi. Mas malaking panganib ang kulang na dialysis. Pinoprotektahan din ng banayad na pag-alis ng likido ang daloy ng dugo sa inunan.",
       "Dili. Panalipdan sa dialysis ang bata pinaagi sa pagpabiling ubos sa hugaw. Mas dakong peligro ang kulang nga dialysis. Panalipdan usab sa hinay nga pagkuha sa likido ang agos sa dugo paingon sa inunan.",
       "Ali. Proteksyunan ning dialysis ing anak king pamanatili a mababa ing dinat. Mas maragul a panganib ing kulang a dialysis. Proteksyunan mu rin ning mahinahun a pamilako king likidu ing daluy ning dayat king inunan.")),
     (("Can I keep my usual three sessions if I feel well?", "Puwede ko bang ituloy ang karaniwang tatlong sesyon kung maayos ang pakiramdam ko?", "Mahimo ba nako ipadayon ang naandang tulo ka sesyon kung maayo ang akong pamati?", "Malyari ku bang ituluy ing karaniwang atlung sesyun nung mayap ing pakiramdam ku?"),
      ("Feeling well does not show the baby's exposure. The blood test (BUN below 35 mg/dL) and ultrasound guide the plan. Too much fluid around the baby can be a sign that you need more dialysis.",
       "Hindi ipinapakita ng maayos na pakiramdam ang nalalantad sa sanggol. Ang blood test (BUN na mas mababa sa 35 mg/dL) at ultrasound ang gumagabay sa plano. Ang sobrang tubig sa paligid ng sanggol ay maaaring senyales na kailangan mo ng mas maraming dialysis.",
       "Ang maayong pamati dili magpakita sa naabot sa bata. Ang blood test (BUN ubos sa 35 mg/dL) ug ultrasound ang mogiya sa plano. Ang sobra nga tubig palibot sa bata mahimong timailhan nga kinahanglan nimo ang mas daghang dialysis.",
       "Ing mayap a pakiramdam e na ipakit ing datang king anak. Ing blood test (BUN mababa king 35 mg/dL) at ultrasound ing gagabay king plano. Ing sobrang danum king palibut ning anak malyari yang tanda a kailangan mu ing mas dakal a dialysis.")),
     (("My doctor found a kidney problem during pregnancy and wants a biopsy. Is that safe?", "Nakakita ang doktor ng problema sa bato habang buntis ako at gusto ng biopsy. Ligtas ba iyon?", "Nakakita ang doktor og problema sa kidney samtang mabdos ko ug gusto og biopsy. Luwas ba kana?", "Akit ning doktor ing problema king batu kabang buntis ku at buri nang biopsy. Ligtas ba iyan?"),
      ("In the first two trimesters, it is usually safe when the result will change treatment. In a French study of 76 pregnant women, it gave an answer in 95 of 100, and 1 woman in 76 needed a blood transfusion.",
       "Sa unang dalawang trimester, kadalasang ligtas ito kapag babaguhin ng resulta ang gamutan. Sa isang pag-aaral sa France ng 76 na buntis, nagbigay ito ng sagot sa 95 sa 100, at 1 sa 76 na babae ang nangailangan ng blood transfusion.",
       "Sa unang duha ka trimester, kasagaran luwas kini kung usbon sa resulta ang pagtambal. Sa usa ka pagtuon sa France sa 76 ka mabdos, naghatag kini og tubag sa 95 sa 100, ug 1 sa 76 ka babaye ang nanginahanglan og blood transfusion.",
       "King mumunang adwang trimester, kadalasan ligtas ya nung babayuan ning resulta ing panggamut. King metung a pag-aral king France da reng 76 a buntis, megbie yang sagot king 95 king 100, at 1 king 76 a babai ing mengailangan blood transfusion.")),
   ]),
   ("qlist", [
     ("How many hours of dialysis a week will I need, and who will pay for the extra sessions?", "Ilang oras ng dialysis kada linggo ang kailangan ko, at sino ang magbabayad sa dagdag na sesyon?", "Pila ka oras sa dialysis matag semana ang akong kinahanglan, ug kinsa ang mobayad sa dugang nga sesyon?", "Pilan a oras ning dialysis king balang dominggu ing kailangan ku, at ninu ing mamayad king dagdag a sesyun?"),
     ("Which of my medicines must stop, and what replaces them?", "Alin sa mga gamot ko ang dapat ihinto, at ano ang kapalit?", "Hain sa akong mga tambal ang kinahanglan ihunong, ug unsay ilis?", "Nanu kareng gamut ku ing dapat itigil, at nanu ing kapalit?"),
     ("What is my BUN target, and how often will you check it?", "Ano ang target kong BUN, at gaano kadalas ninyo itong susuriin?", "Unsa ang akong target nga BUN, ug unsa kadalas ninyo kini susihon?", "Nanu ing target kung BUN, at kapilan yu ne suririn?"),
     ("Which hospital will I give birth in, and does it have dialysis and a NICU?", "Saang ospital ako manganganak, at may dialysis at NICU ba ito?", "Asa nga ospital ko manganak, ug aduna ba kini dialysis ug NICU?", "Nukarin a ospital ku manganak, at atin ya bang dialysis at NICU?"),
   ]),
  ]},

 {"id": "p-tools", "pill": "Keep Going",
  "tag": ("Keep Going", "Magpatuloy", "Padayon", "Tuluyan Me"),
  "h2": ("Related guides", "Mga kaugnay na gabay", "Mga may kalabutan nga giya", "Deng kaugnay a gabay"),
  "blocks": [
   ("p", ("For pregnancy at earlier stages of kidney disease, after a transplant, or with lupus, read <a href=\"ckd-and-pregnancy.html\">Chronic Kidney Disease (CKD) and Pregnancy</a>.",
          "Para sa pagbubuntis sa mas maagang yugto ng sakit sa bato, pagkatapos ng transplant, o may lupus, basahin ang <a href=\"ckd-and-pregnancy.html\">Chronic Kidney Disease (CKD) at Pagbubuntis</a>.",
          "Para sa pagmabdos sa mas sayong ang-ang sa sakit sa kidney, human sa transplant, o may lupus, basaha ang <a href=\"ckd-and-pregnancy.html\">Chronic Kidney Disease (CKD) ug Pagmabdos</a>.",
          "Para king pamagbuntis king mas masanting a yugtu ning sakit king batu, kaibat ning transplant, o atin lupus, basan me ing <a href=\"ckd-and-pregnancy.html\">Chronic Kidney Disease (CKD) at Pamagbuntis</a>.")),
  ]},
]

FIG_TEXT = {}
