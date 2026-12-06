/* Kasama story: all text and scene order. Fictional people. Translation-ready: text lives only here. */
(function(root){
  'use strict';
  const L=function(scene,who,text,cue){ const b={type:'line',scene:scene,who:who,text:text}; if(cue) b.cue=cue; return b; };
  const T=function(scene,task,mode,prompt,sr,done,cue){ const b={type:'task',scene:scene,task:task,mode:mode,prompt:prompt,sr:sr,done:done}; if(cue) b.cue=cue; return b; };

  const story={
    note:'A story about living with dialysis. Ten short chapters, about 25 minutes. Some moments are meant to feel frustrating.',
    fiction:'Lola Ising, Liza and everyone else in this story are fictional.',
    chapters:[
      {id:'umaga',n:1,title:'Umaga',sub:'Morning',player:'ising',beats:[
        L('glass','narrator','Morning. The kitchen is gray and quiet.','motifthin'),
        L('glass','narrator','Ising wakes with a dry mouth. She is sixty-eight, and she knows this mouth well.'),
        L('glass','narrator','The glass is on the table. It is small. She has had it for a year.'),
        T('glass','glass','now','Drink from the glass.','You lift the glass and drink. Your mouth is still dry. You drink again. Still dry.','The glass is empty. The dryness stays.','sip'),
        L('bottle','narrator','On the shelf, the bottle with today\'s marks. It is already low for this hour.','glass'),
        L('bottle','voice','Nay, that one is for the whole day.'),
        L('bottle','narrator','A hand slides the bottle out of reach. Not rudely. Carefully.','step'),
        L('bottle','ising','I only wanted a sip.'),
        L('bottle','narrator','In the next room a tap runs. She listens to it.','pour')
      ]},
      {id:'gamot',n:2,title:'Gamot',sub:'Pills',player:'ising',beats:[
        L('pillbox','narrator','The pill box sits by the rice cooker. Seven lids, seven days.','motifthin'),
        L('pillbox','narrator','Today\'s lid. Which one is today?'),
        T('pillbox','pills','now','Find today\'s lid and open it.','You reach for today\'s lid. The labels look different each time you read them. You are not sure which one is today.','Today\'s lid. Probably.','rattle'),
        L('pillbox','narrator','So many. She counts them with a finger. Counts again.'),
        L('pillbox','ising','I took these yesterday. Didn\'t I?'),
        L('pillbox','voice','Yes, Nay. I saw you.'),
        L('pillbox','narrator','Yesterday is there. It is just not sharp.'),
        L('pillbox','narrator','She swallows them one by one. The lid clicks shut.','lid')
      ]},
      {id:'timbangan',n:3,title:'Timbangan',sub:'The scale',player:'ising',beats:[
        L('scale','narrator','The scale lives by the bathroom door.','motifthin'),
        L('scale','voice','Step on, Nay. Every morning, remember?'),
        L('scale','ising','I remember.'),
        T('scale','scale','now','Step on the scale.','You step on. The dial swings and settles on a mark. Nothing tells you whether it is good or bad.','The dial stops. Nobody says what it means.','scale'),
        L('scale','voice','Hm.','sigh'),
        L('scale','narrator','A pencil scratches in a notebook. The notebook closes.'),
        L('scale','ising','Forty years I marked other people\'s work. Now I am the one being marked.'),
        L('scale','narrator','She steps down. The floor is cold, and steady.')
      ]},
      {id:'noon',n:4,title:'Noon',sub:'Before',player:'ising',beats:[
        L('kitchen','narrator','Years ago. The kitchen is loud and warm.','sizzle'),
        L('kitchen','narrator','Rice is on. Onions wait on the board. Everyone is coming home.'),
        T('kitchen','cook','then','Cook for the family.','You chop, stir and taste. Every step works the first time you try it.','The pot fills the room with steam.','chop'),
        L('kitchen','ising','Taste. A little more. There.'),
        L('kitchen','voice','Ma, is it ready yet?'),
        T('kitchen','glass','then','Fill a glass for the child.','You tip the pitcher. Water pours freely. Nobody counts it.','She drinks it all and asks for more.','pour'),
        L('kitchen','ising','More? Always more.'),
        L('kitchen','narrator','Everything she touches works. She does not notice. Nobody does.','motiffull')
      ]},
      {id:'biyahe',n:5,title:'Biyahe',sub:'The ride',player:'ising',beats:[
        L('jeepney','narrator','Afternoon. The jeepney smells of rain and diesel.','motifthin'),
        L('jeepney','narrator','Someone has carried her bag to the corner. A hand helps her up the step.','engine'),
        T('jeepney','ride','now','Pass your fare up to the driver.','You pass your fare from hand to hand up the jeepney. It reaches the driver. Nothing goes wrong.','The driver nods. "Magandang hapon, Lola."','coins'),
        L('jeepney','narrator','The road is long, and familiar. She knows every pothole.'),
        L('unitdoor','narrator','The unit door. The guard lifts a hand.','door'),
        L('unitdoor','nurse','Lola Ising! Good afternoon. Your chair is ready.'),
        L('unitdoor','ising','Good afternoon, hija.'),
        L('unitdoor','narrator','Here, people say her name before she has to. She is not a mark in a notebook.')
      ]},
      {id:'makina',n:6,title:'Makina',sub:'The machine',player:'ising',beats:[
        L('chair','narrator','The chair. The machine. The hum begins.','motifthin'),
        L('chair','narrator','Four hours. Three times a week. She has stopped saying it aloud.','hum'),
        L('clock','narrator','The clock on the wall does not seem to move.'),
        T('clock','clock','now','Watch the clock.','You tap to move the hands along. They barely move. A minute takes much longer than a minute.','Time passes anyway.','tick'),
        L('crossword','narrator','The crossword. A pencil. She knows this word. She knew it yesterday.'),
        T('crossword','crossword','now','Fill in the crossword.','You write letters in. As you reach for the next one, the ones you wrote fade from the page.','The grid is half empty again. She puts the pencil down.','pencil'),
        L('crossword','ising','I taught spelling for thirty years.'),
        L('chair','narrator','A chime from the machine. Someone checks it. Someone checks her.','chime')
      ]},
      {id:'pulikat',n:7,title:'Pulikat',sub:'The cramp',player:'ising',beats:[
        L('callbutton','narrator','Late in the session. Her calf tightens.','motifthin'),
        L('callbutton','narrator','A knot. Then a fist.'),
        L('callbutton','ising','Ay.'),
        T('callbutton','call','now','Press the call button.','You reach for the call button. It slides away from your finger. You reach again. It slides away again.','Before you reach it, a nurse is standing at your chair.','bell'),
        L('nurse','nurse','I saw it on the screen, Lola. Pull your toes back toward you. Slowly.','step'),
        L('nurse','narrator','The knot lets go a little at a time.'),
        L('nurse','nurse','Next time, call early. Don\'t wait until it is bad.'),
        L('nurse','ising','I don\'t like to bother anyone.'),
        L('nurse','nurse','It isn\'t a bother. It\'s the job.'),
        L('chair','narrator','The machine hums on. She breathes with it.','sigh')
      ]},
      {id:'hagdan',n:8,title:'Hagdan',sub:'The stairs',player:'ising',beats:[
        L('stairs','narrator','Home. The stairs are not many. They are enough.','motifthin'),
        L('stairs','narrator','Her legs feel borrowed.'),
        T('stairs','stairs','now','Climb the stairs.','You tap to climb. Each step needs one more tap than the last.','The top. She leans on the rail until her breath returns.','step'),
        L('classroom','narrator','Years ago. The school stairs. A line of small shoes behind her.'),
        T('classroom','stairs','then','Lead your class up the stairs.','You tap once for each step. Every tap climbs one step.','At the top, the children cheer. She is not even tired.','step'),
        L('evening','narrator','Evening. The house is tired too.'),
        L('evening','voice','Nay, did you take the evening ones?'),
        L('evening','ising','Stop. I am not a child to be counted.'),
        L('evening','narrator','The voice goes quiet. The kitchen stays quiet.'),
        L('evening','narrator','Behind her, a chair scrapes. She hears it, and says nothing.','sigh')
      ]},
      {id:'kasama',n:9,title:'Kasama',sub:'Companion',player:'liza',beats:[
        L('dawn','narrator','4:30. The same day, from the other side of the door.','birds'),
        L('dawn','narrator','Liza is up before the birds. Her child sleeps on.'),
        T('bottle','mark','now','Fill the bottle. Mark the day. Sort the pills.','You fill the bottle and mark where each part of the day ends. You sort the pills into the box. Everything works. There is just a lot of it.','The box is full. The bottle looks small.','water'),
        L('bottle','liza','It looks small to me too.'),
        L('bottle','narrator','Later she will slide it out of her mother\'s reach. She practices doing it gently. There is no gentle way.'),
        L('scale','narrator','At the scale she reads the dial and writes it down. She says, "Hm."'),
        L('scale','narrator','She means: I am scared. It comes out sounding like a grade.'),
        L('pile','narrator','Then the rest arrives.','buzz'),
        T('pile','pile','now','Handle what comes in.','Things keep arriving: a fare to find, a message from work, your child\'s baon to pack, the scale log to fill in. They arrive faster than you can clear them. Then some are set down for you.','Some things are set down. Not all of them. Enough.','coins'),
        L('waiting','narrator','Outside the unit, four hours are just four hours.'),
        T('waiting','wait','now','Wait outside the unit. Do the crossword.','You fill in the crossword. The letters stay where you put them.','Every word fits. It is not a victory. It is a quiet hour.','pencil'),
        L('waiting','liza','Nay knew this one. She always did.'),
        L('waiting','narrator','Through the glass she can see the chair, and the back of a gray head. Her mother, who taught half this town to spell.'),
        L('waiting','narrator','Liza does not know how to say this out loud. So she waits.')
      ]},
      {id:'bukas',n:10,title:'Bukas',sub:'Tomorrow',player:'liza',beats:[
        L('stairs','narrator','Home. The stairs again.','step'),
        L('stairs','narrator','Liza climbs one step behind her mother. Her hands stay close, and do not touch.'),
        T('stairs','hold','now','Press and hold to steady her.','You press and hold. Your hand stays near her back while she climbs.','At the top, her mother breathes. Liza lets go.','hold'),
        L('hands','narrator','Evening. The pill box on the table.'),
        L('hands','ising','Let me.'),
        L('hands','narrator','Ising\'s hand covers Liza\'s on the lid. Warm. A little unsteady. Steady enough.'),
        L('hands','ising','I was sharp with you.'),
        L('hands','liza','I know, Nay. I\'m tired too.'),
        {type:'choice',scene:'tomorrow',prompt:'Two small changes for tomorrow. Pick two.',pick:2,options:[
          {id:'ice',text:'Ice chips in a small cup, and a mouth rinse on the shelf'},
          {id:'salt',text:'Less salt in the soup, for everyone'},
          {id:'organizer',text:'Ask the team about a pill organizer and a medicine check'},
          {id:'early',text:'Call the nurse early when a cramp starts'},
          {id:'help',text:'Ask the unit\'s social worker how to share the load'}
        ]},
        L('tomorrow','narrator','Tomorrow is still a dialysis day. It is a little lighter. That is enough to start.','motiffull')
      ]}
    ],
    cards:[
      {id:'thirst',chapters:['umaga','noon'],title:'Thirst',
        felt:'The glass was never enough, and the bottle was taken away.',
        why:'Salt makes anyone thirsty. A fluid limit asks the body to ignore that, and the body does not ignore it. This is physical, not weak will.',
        helps:'Eating less salt is the most effective way to ease thirst. Ice chips, small cups and mouth care also help.',
        tellTeam:false,guide:'fluid-management-dialysis'},
      {id:'weight',chapters:['timbangan'],title:'The scale',
        felt:'The scale gave a number, and nobody said what it meant.',
        why:'The scale mostly tracks fluid, not fat and not failure. It helps guide how much the machine removes.',
        helps:'Ask your team what the number means for you.',
        tellTeam:false,guide:'dry-weight-determination'},
      {id:'thinking',chapters:['gamot','makina'],title:'Thinking and memory',
        felt:'The labels moved, and the letters faded.',
        why:'Trouble with attention and memory is common in advanced kidney disease and on dialysis. It has several causes. It is not laziness or stubbornness.',
        helps:'Report it, so the team can look into it.',
        tellTeam:true,guide:'kidney-brain-axis-cognitive-dysfunction-ckd'},
      {id:'pills',chapters:['gamot'],title:'So many pills',
        felt:'Seven lids, and too many pills in each.',
        why:'A large daily pill count is normal on dialysis, and it is hard to manage.',
        helps:'A pill organizer and a medicine review with the team.',
        tellTeam:true,guide:null},
      {id:'session',chapters:['biyahe','makina'],title:'The four hours',
        felt:'Four hours in a chair, and a clock that would not move.',
        why:'Hemodialysis takes about four hours, three times a week. People fill the time in different ways: puzzles, reading, rest, talk with the staff. A full session is part of the treatment, so it should not be cut short.',
        helps:'Bring something to do, and tell the team what makes the hours easier.',
        tellTeam:false,guide:'starting-dialysis-new-beginning'},
      {id:'cramps',chapters:['pulikat'],title:'Cramps',
        felt:'A knot in the calf, and a button that would not be found.',
        why:'Cramps are more likely when a large amount of fluid has to be removed during a session.',
        helps:'Smaller gains between sessions help. Tell the nurse early, before the cramp is bad.',
        tellTeam:true,guide:'dialysis-cramps-stasis-pigmentation'},
      {id:'after',chapters:['hagdan'],title:'After dialysis',
        felt:'The stairs took more with every step.',
        why:'Many people need hours to recover after a session. It varies from person to person.',
        helps:'Treat the hours after dialysis as spent, not free, and say how you feel.',
        tellTeam:true,guide:'post-dialysis-fatigue'},
      {id:'mood',chapters:['hagdan'],title:'Mood',
        felt:'A sharp word, and then a quiet kitchen.',
        why:'Irritability and low mood are common with kidney failure, and with caregiving too.',
        helps:'Say so out loud. Both of you can tell the team.',
        tellTeam:true,guide:'ckd-mental-health-sleep'},
      {id:'partners',chapters:['kasama','bukas'],title:'The one who goes along',
        felt:'A second day of work that nobody sees.',
        why:'Caregiver strain is common.',
        helps:'The unit team, including the social worker, can help. Ask.',
        tellTeam:true,guide:'caregiver-guide-ckd'}
    ],
    sources:[
      "Bossola, M., Pepe, G., & Vulpio, C. (2018). The frustrating attempt to limit the interdialytic weight gain in patients on chronic hemodialysis: New insights into an old problem. Journal of Renal Nutrition, 28(5), 293–301. https://doi.org/10.1053/j.jrn.2018.01.015",
      "Murray, A. M., Tupper, D. E., Knopman, D. S., Gilbertson, D. T., Pederson, S. L., Li, S., Smith, G. E., Hochhalter, A. K., Collins, A. J., & Kane, R. L. (2006). Cognitive impairment in hemodialysis patients is common. Neurology, 67(2), 216–223. https://doi.org/10.1212/01.wnl.0000225182.15532.40",
      "Chiu, Y.-W., Teitelbaum, I., Misra, M., de Leon, E. M., Adzize, T., & Mehrotra, R. (2009). Pill burden, adherence, hyperphosphatemia, and quality of life in maintenance dialysis patients. Clinical Journal of the American Society of Nephrology, 4(6), 1089–1096. https://doi.org/10.2215/CJN.00290109",
      "Chou, J. A., & Kalantar-Zadeh, K. (2017). Volume balance and intradialytic ultrafiltration rate in the hemodialysis patient. Current Heart Failure Reports, 14(5), 421–427. https://doi.org/10.1007/s11897-017-0356-6",
      "Rayner, H. C., Zepel, L., Fuller, D. S., Morgenstern, H., Karaboyas, A., Culleton, B. F., Mapes, D. L., Lopes, A. A., Gillespie, B. W., Hasegawa, T., Saran, R., Tentori, F., Hecking, M., Pisoni, R. L., & Robinson, B. M. (2014). Recovery time, quality of life, and mortality in hemodialysis patients: The Dialysis Outcomes and Practice Patterns Study (DOPPS). American Journal of Kidney Diseases, 64(1), 86–94. https://doi.org/10.1053/j.ajkd.2014.01.014",
      "Palmer, S., Vecchio, M., Craig, J. C., Tonelli, M., Johnson, D. W., Nicolucci, A., Pellegrini, F., Saglimbene, V., Logroscino, G., Fishbane, S., & Strippoli, G. F. M. (2013). Prevalence of depression in chronic kidney disease: Systematic review and meta-analysis of observational studies. Kidney International, 84(1), 179–191. https://doi.org/10.1038/ki.2013.77",
      "Gilbertson, E. L., Krishnasamy, R., Foote, C., Kennard, A. L., Jardine, M. J., & Gray, N. A. (2019). Burden of care and quality of life among caregivers for adults receiving maintenance dialysis: A systematic review. American Journal of Kidney Diseases, 73(3), 332–343. https://doi.org/10.1053/j.ajkd.2018.09.006"
    ],
    closing:{
      title:'For the one who goes along',
      text:'If you are the Liza in your family: your rest is part of the care. Ask for help before you are empty. You are allowed to be tired, and you are allowed to say so.'
    }
  };

  if(typeof module==='object'&&module.exports) module.exports=story;
  if(root) root.KASAMA_STORY=story;
})(typeof window!=='undefined'?window:globalThis);
