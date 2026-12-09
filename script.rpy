#idk
default lynx_event = False
default mila_event = False
default juju_event = False
default artur_event = False
default let_her_go = False
default a_free_soul = False
default nuzzle = ""
default nuzzlev2 = ""

#rl or whatever
default artur_rl = 0
default lynx_rl = 0
default mila_rl = 0
default juju_rl = 0
default vivienne_rl = 0
default met_vivienne = False
default mila_rl_lynx = 2
default artur_rl_lynx = 2
default juju_rl_lynx = 2
default katie_rl_lynx = 2
default vivienne_rl_lynx = 1
default hunger_lv = 0
default comforted_mila = False
default lynx_pov = False
default lynx_lily_drawn = False

#not so funny tragedies
default lynx_dead = False
default mila_dead = False
default artur_dead = False
default juju_dead = False
default katie_dead = False
default vivienne_dead = False
default current_act = 0

#peak shipping
default pairing_m_l = False
default pairing_a_j = False
default pairing_k_v = False

#alt/good ending:
default pairing_m_a = False
default pairing_k_j = False
default pairing_l_v = False
default juju_rescued = False
default mila_rescued = False
default artur_rescued = False

# lynx is a black cat (black york chocolate)
# artur is pure orange energy and we all know it (orange domestic shorthair)
# mila is a fluffy white cat (white ragdoll)
# juju is a tricolor cat, cool af (calico american shorthair)
# katie is a grey cat btw (grey nebelung)
# vivienne is a white with black spots cat (bicolor maine coon)

#for normal game, Project Golden Lily shall do

#we are all witnesses to a tragedy.
#act 1 = yay food, act 2 is lore dumping, act 3 is separation and act 4 is finale or tragedy.

#better plot: everyone is in coma and in bodies of cats
#idk why. also:

#artur sets fire and begins a massive catastrophe (worse ending, only katie survives)
#dance against death roulette ending (lynx and vivienne dies)
#the death of grace ending starting in a domino effect and fight (mila, lynx and artur dies)

#the partners in death ending (vivienne and lynx survives independent of the rest)
#requiem for love (juju/artur/mila disappears or are taken away while kvl gets out of coma)

#and the good ending (everyone lives)


#so is best to do in act 3
#definitely juju route (everyone there in festival as artur is easy to sight) (The Dream Realized)
#followed by mila detour (vivienne may or not grab lynx back into the group) (Lovers of The Reverie)
#then lynx route (with enough rl and reflexes you can save everyone) (Savior of The Broken)
#or maybe artur route (since as long as you have enough rl you can save everyone) (A Busy Kittie Cat)
#and mila outcast (mostly doomed but i guess if you can keep vivilyn alive..) (The Words Now Unsaid)

#but if skill issue the best to worst are:
#definitely juju route (still good ending) (The Dream Realized)
#followed by mila detour (theyre alive at least ig, even if pairings are different) (Our Final Elegy)
#then lynx route (hey, at least theyre alive. just taken away.) (For The Lost And The Loved)
#and mila outcast (either lynx/vivi dies outright or on the end with a bang) (For A World Of Our Own)
#and worst case, artur route (domino effect that kills everyone basically) (Graveyard of Dreamers)


define cm = Character(_("Classmate"))
define k = Character("Katie", color="5D6161")
define m = Character("Mila", color="FFFFFF")
define j = Character("Juju", color="FFDD8C")
define a = Character("Artur", color="FFAE00")
define l = Character("Lynx", color="525252")
define m_a = Character("Mila & Artur", color="FFFFFF")
define evr = Character(_("Everyone"))
define v = Character("Vivienne", color="2D3834")
define v_k = Character("Vivienne & Katie")

define text_pool = [
    "Fight for what you believe in, okay?",
    "And we thought we could change fate.",
    "Mockery against heaven, is that what we became?",
    "Then, there was none.",
    "So, have you found a reason to fight yet?",
    "We are all slaves to history. Even after everything....",
    "Every dream we ever had could never save you.",
    "Katie, Katie, can you hear my plea?",
    "Artur is quicker than Juju. - Artur",
    "All the things she said, running through my head...",
    "Forgive me Mila, for i had a dream.",
    "Bleh.",
    "Vae victis fortunarum!",
    "O luna, audi preces meas...",
    "This game is a banger, we lost 4 cats and a girl for it.",
    "Don't forget, i'm with you in the dark.",
    "We don't know no more aaaaa...?",
    "Without beginning or end, the world cycles upon the infinite.",
    "I have never hurt a fly, but i have got walls to climb!",
    "Tested on Linux, on a Google TV and on a Hackintosh. Those cats truly are lost, huh",
    "Quo vadis pater?",
    "This is not a rereading of 2023 events",
    "This is also not a rereading of 2026 events",
    "Hopefully this is also not a prophecy"
]

define text_pool_pt = [
    "Lute pelo que você acredita, certo?",
    "E nós achávamos que poderíamos mudar o destino.",
    "Uma piada contra o céu; foi isso que nos tornamos?",
    "E então, não restou ninguém.",
    "Então, já encontrou uma razão para lutar?",
    "Somos todos escravos da história. Mesmo depois de tudo...",
    "Todo sonho que tivemos jamais poderia salvar você.",
    "Katie, Katie, consegue ouvir meu apelo?",
    "Artur é mais rápido que Juju. - Artur",
    "All the things she said, running through my head...",
    "Me perdoe, Mila, pois eu tinha um sonho.",
    "Bleh.",
    "Vae victis fortunarum!",
    "O luna, audi preces meas...",
    "Este jogo é bom demais; perdemos quatro gatos e uma garota por causa dele.",
    "Don't forget, i'm with you in the dark.",
    "A gente já não sabe mais aaaaa...?",
    "Sem começo nem fim, o mundo gira perante o infinito.",
    "I have never hurt a fly, but i have got walls to climb!",
    "Testado no Linux, numa Google TV e num Hackintosh. Esses gatos estão mesmo perdidos, hein?",
    "Quo vadis pater?",
    "Esta não é uma releitura dos acontecimentos de 2023.",
    "Esta também não é uma releitura dos acontecimentos de 2026.",
    "Tomara que isto também não seja uma profecia."
]


label splashscreen:

    scene black with dissolve

    show text _("A Cat's Dream shall never die.") with dissolve
    with Pause(3)

    hide text

    show text _("Prototype in indev version. no arts and song available. Be wary.") with dissolve
    with Pause(3)

    hide text

    menu:
        "Choose a language / Escolha o idioma."
        "English":
            $ renpy.change_language(None)
            $ content_warning = "CONTENT WARNING: \nsocial rejection, isolation, implied abuse and emotional distress; \ndeath and suicidal themes; \nanimals in danger; and sudden lights."
            $ lc_text = renpy.random.choice(text_pool)
        "Português":
            $ renpy.change_language("portuguese")
            $ content_warning = "AVISO DE CONTEÚDO: \nRejeição social, isolamento, implicações de abuso e sofrimento emocional; \nmorte e temas de suicídio; \nanimais em perigo; e luzes repentinas."
            $ lc_text = renpy.random.choice(text_pool_pt)

    show text "[content_warning]" with dissolve
    with Pause(10)
    hide text

    show text "[lc_text]" with dissolve
    with Pause(3)

    hide text

#    scene cchla_ext

#    cm "Do you think, that maybe, there is a way out of this?"

#    k "I think it does. But, am I truly the one meant to be answering it?"

#    k "Do you take pity on me, just because i am another person soon to be expelled?"

#    k "Do you, sir?"
    
#    cm "I do not, because you deserved it, at the very end."

#    k "So, tell me. What is the purpose of such thing? Just to say your concept of justice is better than ours?"
    
#    k "You are no different from those above us, you know that?"

#    k "You are a traitor. A liar. And all... For what?"

#    cm "So, its official. Love it, hate it, you are now free. For what, though? So, let it be."

    return


label start:
    #$ current_act = 3
    #jump outcast
    $ current_act = 1

    scene black with dissolve
    with Pause(1)

    show text _("Somewhere, in the outskirts of CCS...")
    with Pause(3)

    scene ccs_ext with dissolve
    with Pause(1)

    k "I feel weird. Why? Why did this happen? WHY?"

    "A dizzying sensation storms your heart."

    scene black
    with Pause(1)

    show text _("Act 1 - Scattered Angels") with dissolve
    with Pause(3)

    show text _("2 Hours later....") with dissolve
    with Pause(3)

    scene ccs_ext with dissolve
    with Pause(1)

    k "Ugh.. why do i feel.."

    k "{cps=60}WHAT-{/cps}" with vpunch

    k "{cps=60}I'm.... a cat?!?{/cps}"

    $ discord.update(state=_("Expelled and now turned cat."), details=_("Act 1/4 - Scattered Angels"))

    k "Great. that is all i needed."

    "You walk aimlessly by the streets of the campus."

    $ renpy.notify(_("You feel a little hungrier.."))
    $ hunger_lv += 1

    scene demid_ext with dissolve

    k "Ugh, i am hungry. I heard some cats hijacked the RU, maybe i could join them or something."

    menu beginnings:
        k "Do i, or do i not?"
        "To be honest, i should. It's easier.":
            k "Well, it's certainly better to just find the pros, no?"
        "Why would i do that, now that i come think of it?":
            k "I feel like there's no reason to do so."
            $ a_free_soul = True
            $ freedom_or_loneliness.grant()

    scene black with dissolve
    with Pause(1)

    if a_free_soul == False:
        show text _("The flowers slowly bloom once more.")
        with Pause(3)
    else:
        show text _("The flowers wither once more.")
        with Pause(3)

    hide text
    with Pause(1)
    scene ru_forest with dissolve

    "Huh? another cat? Though your appearance reignites a memory in me i seem to have forgotten..."

    k "{cps=14}Hello? \nhello?? \nWho are you? \nHi?{/cps}"

    "Well, i am myself!"

    k "Not funny, who are you?"

    "Guys, look, another friend!"

    m "I feel like she shall do a fine addition to our group!"

    m "I am Mila, and im pleased to meet you! \nThose are Artur, Juju and Lynx!"

    m "Soo, what brings you here?"

    if a_free_soul:
        k "I am just walking around here, okay."
    else:
        k "I was trying to find whoever stole food so i could have some."

    m "Ooh, i see! Well, i guess we could be companions for now and hopefully more."
    $ mila_rl += 1

    a "Do you think she could be chaotically good?"

    l "Please, Artur, just calm down for a moment."

    j "Well, the team now grows!"

    if not a_free_soul:
        k "Yeah, i guess it does. Not like i have any other option."

        k "Though im hungry. Why am i a cat? Do i eat the same as i would normally?"
        $ hunger_lv += 1

        l "Yeah, kinda. You can eat your former things, though in this form... I dont think we should."

        l "Even if those very rich cats eat from anything possibly, they have health checks and people to care, we don't."

        k "Yeah. So, food? How can i?"

        "Juju nuzzles by your side, as you try to get cozy in a cat's body"

        j "Aah... I guess we can find some food now."
        $ juju_rl += 1

        k "Am i that fluffy?"

        k "This body is so.... yeah."

        menu freepointsiguess:
            "I crave someone's warmth, i think."
            "Nuzzle by Mila's side":
                $ mila_rl += 1
                $ nuzzle = "Mila"
                m "Oh, darling. That's... You're cute, i will give you that."
                m "Don't get too cozy, though, or i will keep asking for more."
            "Nuzzle by Artur's side":
                $ artur_rl += 1
                $ nuzzle = "Artur"
                a "Mmhmmmm... Okay okay, i got it, you're clingy, now lets go!"
                a "You certainly have other cool things to do too, with me!"
            "Nuzzle by Lynx's side":
                $ katie_rl_lynx += 1
                $ lynx_rl += 1
                $ nuzzle = "Lynx"
                l "....I... what? Why? Uh, i guess... if you need it..."
                l "...maybe it's for the best, then."
            "Nuzzle by Juju's side":
                $ juju_rl += 1
                $ nuzzle = "Juju"
                j "Oh, this is nice.. I knew you would love this!"
                j "You can always count on me for more!"
            "Do nothing":
                $ nuzzle = ""
    
    "You keep wondering what this world has on store for you."

    if nuzzle != "" and not a_free_soul:

        k "I see theres at least a good thing about this."

        k "Maybe i will be cozy and this will all be alright. Hopefully."

        m "That's all we all hope, miss."
        
    m "What is your name, also, may i ask?"

    k "I'm Katie."

    m "That's a pretty name!"

    a "Could be fate. Katie, Cat, whatever. *streches himself*"

    j "Geez, Artur. Already on the jokes?"

    l "Yeah.... Artur could make jokes about anything... *yawns*"

    k "I see.."

    k "Wait, is that girl putting food there? Wasn't it banned?"
    $ hunger_lv += 1

    m "Yeah, silly, it was banned. They cannot feed the cats..."

    m_a "But they did not ban discarding foods where cats could reach them!"

    menu stay_or_eat:
        "Stay by their side and wait":
            m "So, i guess we can go now."
            a "I agree, I am just as hungry."
            l "....if you were calmer, maybe you would not?"
            a "Come on, Lynx. just stop being so... tired."
 
            menu who_is_right:
                "Well, calm down both, after all..."
                "...Lynx is right about you, Artur.":
                    "And i could just say things here..."
                    $ katie_rl_lynx += 1
                    $ lynx_rl += 1
                "...Artur is right about you, Lynx.":
                    $ artur_rl += 1
                    "And i could talk so much..."
            
            k "...but both have your own opinions, so lets just eat. I am hungry!"
            "*You munch into the cat food. You feel no more hunger, for now.*"
            $ hunger_lv = 0
            
        "Eat it":
            "*You quickly go and munch into the food spilled on the floor. You feel better now.*"
            $ hunger_lv = 0

    k "Anyways, I feel better now, thank you."
    $ first_meal_of_many.grant()

    menu next_action:
        "Nuzzle on someone?":
            menu nuzzle_choice:
                "Nuzzle by Mila's side":
                    $ mila_rl += 1
                    $ nuzzlev2 = "Mila"
                    m "Mhmm, okay, okay, i see. Just relax, or i will think you like this!"
                    j "Don't you, though?"
                    m "Yeah!"
                    j "So be happy for it!!"
                    $ discord.update(state=_("Fangirling for Mila"), details=_("Act 1/4 - Scattered Angels"))
                "Nuzzle by Artur's side":
                    $ artur_rl += 1
                    $ nuzzlev2 = "Artur"
                    a "Heh, i knew you would quickly fall for the warmth of the cat army!"
                    l "Theres no cat army!"
                    a "Now there is!"
                    l "Fair."
                    $ discord.update(state=_("Rejoicing with Artur"), details=_("Act 1/4 - Scattered Angels"))
                "Nuzzle by Lynx's side":
                    $ katie_rl_lynx += 1
                    $ lynx_rl += 1
                    $ nuzzlev2 = "Lynx"
                    l "I love this, i cant lie. I crave the warmth of-"
                    j "Ohhh, finally something breaks the mask?"
                    l "Ugh. I can feel, okay?"
                    $ discord.update(state=_("Feeling loved with Lynx"), details=_("Act 1/4 - Scattered Angels"))
                "Nuzzle by Juju's side":
                    $ juju_rl += 1
                    $ nuzzlev2 = "Juju"
                    j "*unintelligible noises*"
                    j "*more unintelligible noises*"
                    a "And i am the most chaotic here."
                    $ discord.update(state=_("Embracing the chaos of Juju"), details=_("Act 1/4 - Scattered Angels"))

            
            "You feel a bit closer to them now."
            
        "Sleep?":
            "*You decide to sleep peacefully.*"
            
        "Stretch and walk a little?":
            "*You walk a little, as they keep eating.*"
    
    if nuzzle != "" and nuzzle == nuzzlev2:
        $ no_favorites.grant()
    $ check_rl_achievements()

    scene black with dissolve

    show text _("Some hours later...")
    with Pause(3)

    scene ru with dissolve

    a "So, what is our first adventure going to possibly be?"

    k "Adventure? I just woke up!"

    l "....zzzzz"

    m "I agree with Lynx over there."

    j "Yeah."

    k "Sooo?"

    m "We are tired, at least half of us, don't worry."

    k "Thankfully, yeah."

    m "Is there any place you want to go?"

    l "...Huh? go somewhere? *yawns*"

    m "Oh, my! Guess the sleepyhead woke up."

    l "...I smell someone. *walks inside the RU*"

    scene black

    k "I think i have seen this person somewhere."

    "From here i can see him nuzzling into her incessantly. But why?"

    "I must remember i am here to..."

    "...Why am i here...?"

    m "Are you fine? You closed your eyes while still standing!"

    scene ru with dissolve

    k "I am fine, no worry!"

    m "I really hope!"

    k "But who is she?"

    m "Someone from his past. I think."

    a "Nothing we should worry, though!"

    a "Hopefully."

    "Lynx comes back, seemingly happier."

    l "Missed me?"

    m "*looks at him surprised*"

    k "You liked that girl, didnt you? Smelling her from a mile away.."

    l "Yeah, i did. Now what? Am i not allowed to savour the scent of someone i ought to love but never could because i have been confined to this body?"

    k "No need to-"

    l "Am i not? Oh, come on. My shyness stood on my way for so long, and even if i want to go back, this form allows me to get closer to what i crave."

    j "Don't mind him, Katie! He's like a moth to the moon. No way of him to change until his love burns him down-"

    a "HEY, DONT SAY THAT! IT BRINGS BAD OMEN!!"

    j "Wow. I mean, this is chaos, but hey."

#    k "What's her name?"

#    l "Not saying it."

    m "Anyways... let us talk about something nicer, okay?"

    a "I wonder how many more people we can get here."

    scene black with dissolve
    
    $ here_comes_the_angels.grant()
    $ check_rl_achievements()   

    show text _("Act 1 Finished.") with dissolve
    with Pause(3)
    hide text

    show text _("Act 2 - Ruptures Across Memories") with dissolve
    with Pause(3)

    $ discord.update(state=_("Investigating this chaos..."), details=_("Act 2/4 - Ruptures Across Memories"))
    hide text

    scene cchla_ext with fade

    a "Soooo..."
    $ hunger_lv += 1

    "*Something strolls by*"

    "Huh? Who are you?"

    "I... I am Vivienne."
    if not met_vivienne:
        $ met_vivienne = True
        $ a_new_face.grant()

    m "Oh, pretty."

    v "Thank you, maybe?"

    k "Yeah, pretty name, pretty cat."

    "I see."

    v "I found food also, near here. *drags a little bag*"

    k "You're pretty strong, huh?"

    v "Thank you...?"
    $ vivienne_rl += 1

    m "I think we all gotta eat again. For safety, you know?"

    l "Yes, safety. Just say you're hungry, we won't bite you."
    $ mila_rl_lynx += 1

    "*Lynx munches into the food. Juju follows him*"

    k "You know what? We always have space for one more."

    "*You ate some cat food.*"
    $ hunger_lv = 0

    m "This place brings me bad memories..."

    v "Oh, you want me to leave?"

    m "Ugh. it's not your fault anyways."

    m "Neither it was mine."

    a "Come on, cheer up! At least you didn't set fire to a lab accidentally!"

    evr "WHAT THE-" with vpunch

    m "WHAT DID YOU DO?" with hpunch

    j "OOOH IT WAS YOU?" with vpunch

    l "Can we please calm down?"

    m "Still not worse than the false accusations they put on me."

    m "I was such a nice person to everyone!"

    m "And what they did? They poisoned the drinks of everyone during the yearly course party!"

    l "*listening eagerly*"

    v "*also listening eagerly*"

    m "They blamed ME for it. \nAnd i had no reason to do it. But they didnt believe. And... and..."

    menu:
        "...."
        "Nudge Lynx to comfort her":
            l "Me? Okay."
            k "You know her more."
            "*Lynx nuzzles on her gently.*"
            l "It will be all be fine."
            $ mila_rl_lynx += 1
            $ to_each_their_needs.grant()
            $ pairing_m_l = True
            $ lynx_rl += 1
            $ discord.update(state=_("Being a winglady to Lynx"), details=_("Act 2/4 - Ruptures Across Memories"))

        "Try to comfort her":
            $ mila_rl += 1
            "*You nuzzle on her gently*"
            m "Thanks, Katie."
            $ comforted_mila = True
            
        "Wait":
            pass
        
    m "It was strange, though. I wanted to prove it was a lie."

#    m "'Excuse me sir, there must be someone you confused me for!'"

#    m "If i could only see someone who knew me or someone who cared for..."

    m "But, its better that way."

    a "Yeah. Now you have... friends!"

    if pairing_m_l == True:
        l "And love, if you try enough."
    else:
        l "No love though, Artur. And we all need it."

    a "I see. *looks at Juju.*"

    j "Why are you looking at me??"

#    a "Nothing! It's not like i should look at someone in the center of the chaos!"

#    j "Then come on and run from it!"

    "*She dashes away. Artur quickly follows*"

    l "Come on!"
    
    "*Mila runs behind them. And so does Lynx*"

    k "Wait for me!"
    $ hunger_lv += 1

    scene black with dissolve
    with Pause(2)

    show text _("A few minutes later, somewhere else...")
    with Pause(3)
    
    hide text

    scene ccsa_ext with fade

    l "It was a cold and quiet day."

    l "I was just hoping this day to be like any another."

    l "But..."    

    l "A minor mistake led to a short circuit.."

    l "And that, in turn, ruined everything."

    m "*Listening intently*"

    l "It's... strange. You do a lot of good things, and no one remembers you. \nBut you do a silly mistake..."

    j "And they reduce you to that. At the end, we all have our reasons to be here. But...."

    j "Did we really deserve that? One mistake erasing all good we ever did?"

    j "It's surely an hypocrisy."
    $ juju_rl_lynx += 1

    a "Yeah. Were we all good at what we did?"

    m "That's what it looks like."

    k "Sooo..."

    k "What about you, Juju? Lynx caused a short circuit, Mila was accused of poisoning, Artur set fire... \nAnd you?"

    j "I tried to run away from this, but, okay. I..."

    j "I don't know!"

    j "It was meant to be just a silly joke!"

    j "But, some things happened, and, of course i tried to run away!"

    j "Sadly or not, i broke some things on the way and the college rep was destroyed."
    $ hunger_lv += 1

    j "I ended causing up some uh, infraestructure damage? It was too costly to me to pay. And so, i was kicked."

    a "..."

    a "That's pretty badass i guess."

    a "Hopefully."

    a "I mean, theres not much i can say."

    menu:
        k "Hm.."
        "*pssst* Artur, nudge on her!":
            k "Hey, Artur, do the thing!"
            a "Sure, seems a better idea!"
            k "It is, trust me."
            "Artur nuzzled on Juju."
            $ pairing_a_j = True
            $ partners_in_chaos.grant() 
            $ discord.update(state=_("Being a winglady to Artur"), details=_("Act 2/4 - Ruptures Across Memories"))
        "Wait...":
            pass
        
    
    k "And i was expelled due to a riot. Like, art is meant to be liberating."

    l "I see. I heard of some... happenings. Was that your doing?"

    k "Yeah, why? Proud of it?"

    l "That's cool, but not my kinda thing, i like the peacefulness."

    v "Hey, it's me again. Whatchu guys talking about?"

    m "How we got expelled. Or why. How was your way out, darling?"

    v "Uh... what do you mean? I... don't call me that."

    m "Oh, little thing, you're cute, i will give you that."

    "*suddenly someone passing by says something and grabs artur*"

    a "Hey, let me go!"

    k "And there he goes...."

    "*Some other people also grab Mila.*"

    k "What?"

    k "Seriously?"

    "*Someone grabs Juju, and as you turn back... Lynx is already at someone else arms. And you know you will be next.*"

    k "Oh damn it. Ugh, those pesky people. I will find you."

    k "Vivienne, are you with-"

    "Vivienne is also already taken away. Ugh."

    $ hunger_lv += 1

    if not pairing_m_l and not pairing_a_j and not comforted_mila:
        $ solitary_heart.grant()
    $ act2_again.grant()
    $ check_rl_achievements()

    scene black with dissolve

    show text _("Act 2 Finished.") with dissolve
    with Pause(3)
    hide text

    $ current_act = 3

    show text _("Act 3 - Across Our Lovely Reverie") with dissolve
    with Pause(3)

    hide text

    menu before_storm:
            "Who do i search..."
            "Mila":
                $ hunger_lv += 1
                $ discord.update(state=_("Chasing a benevolent angel..."), details=_("Act 3/4 - Across Our Lovely Reverie"))
                k "I think that girl was from a close department. I will just follow her..."
                scene ce_lounge with dissolve
                m "Mhm."
                "Mila is limp on someone's arms. Guess she's truly one of these ragdoll cats."
                m "Oh, Katie, you're here."
                k "Yeah, you seem to be happy huh."
                $ mila_rl += 1
                m "I am, but even so id rather be with the rest of you."
                k "I see, thank you i guesss?"
                m "So much to wonder. Can i stay here?"
                k "Can you even leave, actually?"
                "*Mila tries to move, but to no avail*"
                k "Eh. Guess we gotta wait. I don't know the time but i guess soon they will need to go to their class and leave you here."
                m "I don't mind, actually. It's..."
                "*They leave her to go for their class, after one last pat.*"
                m "Meh!"
                k "Hey, now we can find the rest!"
                m "Yeah. They also spoke something about a flower festival, so i'm sure we are gonna see many people coming."
                $ mila_rl += 1
                k "So let's just go with it."
                k "Any ideas of where anyone may be?"
                m "Hm... No, actually."
                k "....What? Then how we are going to-"
                m "Let's just walk around, okay!"
                $ hunger_lv += 1
                m "Maybe we can search for... hm... Artur first?"
                k "It makes sense, actually. Any ideas though?"
                m "I think i know a place, maybe."
                scene black
                show text _("Some hours later....") with dissolve
                with Pause(3)
                hide text
                "*The wind blows stronger.*"
                scene cchla_ext with fade
                k "Is this who i think it is?"
                j "Heeey, long time no see!"
                j "Finally i found someone cool again!"
                k "Yeah. I'm happier now."
                $ juju_rl += 1
                j "Also, you don't know who i found in the way here!"
                m "Who?"
                a "MEEEE!"
                k "Great, this will be soo chaotic."
                a "Hey, a little chaos never did bad to anyone!"
                k "Sure, coming from you i don't trust it."
                m "Well, maybe this what we need, Katie. Just chill for a moment."
                $ mila_rl += 1
                j "Alright... yeah. I could take a nap, you know?"
                a "Already?? We barely..."
                "*you hear some rustling far away..*"
                k "Oh, food. I was hungry."
                "You feel your heartbeat quickening."
                menu lynx_trigger:
                    "What to do?"
                    "Eat":
                        $ hunger_lv = 0
                        $ lynx_event = True
                        "Your heartbeat quickens once more. But it's possibly just hunger"
                        $ curtaincall_closer.grant()
                    "Wait for someone.":
                        k "Okay, can we? I'm going."
                        m "Sure, missus."
                        a "Alright! Coming!"
                        $ hunger_lv = 0
                k "So, where was those people going, Artur? You who seem to be more energetic.."
                a "Some sorta flower festival. Wanna check it?"
                k "Yeah, sure."
                k "But it needs to be really now? I just ate..."
                j "Come on, it will be fun!"
                k "Alright, if you say so."
                $ ever_gracious.grant()
                $ check_rl_achievements()
                if lynx_event == True:
                    jump outcast
                else:
                    jump festwalk
            "Lynx":
                $ hunger_lv += 1
                $ discord.update(state=_("Chasing a hopeful soul..."), details=_("Act 3/4 - Across Our Lovely Reverie"))
                k "I know that guy, let me follow him now!"
                scene ru_ext with dissolve
                l "I swear people used to say black cats are a bad omen. So why did they also pick me!"
                k "You're fluffy."
                $ lynx_rl += 1
                if pairing_m_l == True:
                    l "Mila is more fluffy!"
                    k "Oh, the king can't spend a moment without talking about the queen."
                    l "*blushes, or would if his cat form allowed him* \nI... COME ON KATIE! \n*Sighs, though shaking his head*"
                    $ lynx_rl += 1
                k "So, any idea of how to get rid of... *looks at the student holding him*"
                l "No, i dont."
                "*A minute or two later, a bus passes, and the student leaves him to go on the bus*"
                l "Finally. I crave the warmth of someone, not theirs though."
                l "I wonder, though. One of they had a cross. I was taught that cats don't go to heaven, because no soul."
                "You listen intently."
                l "Does that mean we are condemned out of heaven just because we became this, no matter what our actions were?"
                k "Woah, so deep thoughts outta nowhere."
                l "I know, but, like, does a god so lovingly to make many creations decides to throw those who cannot worship him?"
                l "Why? Does the fact we became something other than what he set us as makes us a instant sin meant to be erased?"
                k "I didn't become a cat just to be still reflecting on religious things, please!"
                l "And now that i think, it's not only about cats that this applies to."
                l "I wished to change, to not be simply walking in a place not meant for me."
                l "And i guess, while this is not what i wanted, at least as this i'm free of whatever i was expected to be."
                k "What matters is not what form you have been given, only the form you see yourself as, the one you truly are."
                $ lynx_rl += 1
                l "Thanks...?"
                $ hunger_lv += 1
                l "...I guess now we should search for someone else? Juju perhaps?"
                k "Why Juju?"
                l "Why not Juju?"
                k "I don't know?"
                l "So do we go for her?"
                k "I uh... This is all confusing. Yeah, let's go."
                v "Hey! Found you both."
                $ lynx_rl += 1
                k "We are searching for the rest, did you find anyone on the way here?"
                v "Hm, let me think... No, i didn't."
                if pairing_m_l == False and lynx_rl < 3:
                    l "Hm...."
                    "He seems to be remembering something. What, though?"
                    l "You seem familiar. *Tries to smell something*"
                    v "Hm?"
                    l "Oh, it's just.... Eh... This is strange now. *remembering a close memory*"
                    $ vivienne_rl_lynx += 2
                    $ lynx_rl += 1
                    l "Weren't you a person just... hours ago?"
                    v "I was, but, i don't know, i got... expelled? I just got a letter saying i was expelled, then minutes later i woke up and-"
                    k "We get it, Vivi. Trust me, i get it too."
                    $ vivienne_rl += 1
                    $ vivienne_rl_lynx += 2
                    v "I see... That's less worse then, hopefully?"
                    k "Yeah."
                v "I heard of some festival though. Maybe they are there?"
                l "Yeah, maybe. Do we check it?"
                k "Sure!"
                k "How did you find us though?"
                v "I was strolling by. This is the RU, after all."
                k "Fair enough. Let's keep walking, then."
                $ vivienne_rl += 1
                $ beyond_shadows.grant()
                $ check_rl_achievements()
                jump detourpt1
            "Juju":
                $ hunger_lv += 1
                $ discord.update(state=_("Chasing a lovely dream..."), details=_("Act 3/4 - Across Our Lovely Reverie"))
                k "Ugh, come on, Juju i will find you!"
                scene demid with dissolve
                "*You sighted Juju. She seems to be barely evading them. Thus you meow loudly at them*"
                j "Thanks for the distraction! *manages to run away from the colleague looking on your direction*" with hpunch
                $ juju_rl += 1
                j "They think calico is something insanely rare, but when theres literal nebelungs and york chocolates... yeah"
                k "I am a nebelung? I mean, i didn't see a mirror yet..."
                j "Yeah, a fluffy, quiet nebelung. And im what, a shorthair calico?"
                k "I didn't study it much, you know? The cat knower is lynx, wherever he is."
                j "Hey, we are fine! Don't worry, we can just find the rest now i guess!"
                k "Yeah, any ideas though?"
                $ hunger_lv += 1
                j "Uh, no, sorry!"
                j "We can always try to find everyone. let's.... try Lynx first?"
                j "Like, i can swear he's always somewhere through here."
                k "But he was taken away, no?"
                j "....Oh yeah, there's that."
                j "I can run there, can you though?"
                k "Uh... can we not get dispersed already?"
                j "Come on, it will be fun! Don't be lazy, Katie!"
                k "I'm not lazy, you're just energetic."
                $ juju_rl += 1
                $ hunger_lv += 1
                j "Thank you!"
                k "No worries. We should keep walking to be honest. I think if we just...."
                scene ccs_stadium with dissolve
                j "Woah, you're kinda quick. No match for me, though!"
                m "Uhhhh, are you two who i think?"
                m "Oh, sure it is."
                j "Heyy Mila!"
                k "Found one."
                $ mila_rl += 1
                m "Oh, pleased to see me? Hehe."
                k "We need to find the rest."
                m "I will be honest, i have no idea where they can be."
                k "I don't know no more too. I found you here by accident, and..."
                "*Some steps are heard*"
                l "I.... ugh. I found my way out."
                $ hunger_lv += 1
                l "Not that far to be honest."
                k "Can we leave now? Or do we just wait for the rest to suddenly appear?"
                l "I have heard of a festival on the way here."
                l "We can go there."
                l "Or no, i don't know."
                m "Festival of what?"
                l "Flowers?"
                m "You're gonna give one to someone? Maybe to Juju?"
                j "HEY-"
                l "I'M A CAT, I CANNOT-"
                $ hunger_lv += 1
                m "Hahahaha! Alright, Lyn, i get it."
                m "Let's get going, then!"
                j "Hey!"
                j "Let's..."
                m "Oh, i remember now. You used to be always round here. Running thru this place."
                m "You're still as quick as ever."
                j "I... thanks?"
                k "She's hella quick, so please, DONT RUN I CANT-"
                $ juju_rl += 1
                j "Gotchu!! *dashes back and forth*"
                k "Aaaa- Okay, okay, calm down, let's walk. We will reach there either way."
                $ run_away_again.grant()
                $ check_rl_achievements()
                jump festival_side_a
            "Artur":
                $ hunger_lv += 1
                $ discord.update(state=_("Chasing a chaotic memory..."), details=_("Act 3/4 - Across Our Lovely Reverie"))
                k "Poor Artur, though maybe he will have fun with this."
                scene demid_ext with dissolve
                "*Someone is playing with Artur. As soon as he sights me, he lets a sigh of relief.*"
                a "Katie, finally! It's not the best thing to be passed around like a fluffy ball!"
                $ artur_rl += 1
                k "Yeah, i see. Though it feels nice, from a distance obviously."
                if pairing_a_j == True:
                    k "Do you think Juju already ran away from those people by this time?"
                    a "She's surely quick, i believe she is looong gone. "
                    k "You look proud of her, huh."
                    a "We must be proud of our friends!"
                    k "I know, but... Hm... Guess you found a new liking other than chemistry."
                    a "HEEEEY- \n*tries to get out to go at her, to no avail*"
                k "Guess you will be there for a long time."
                a "Noooooooooooo-"
                k "Come on, it will be fine, i am here."
                $ hunger_lv += 1
                k "Everyone looks so busy. Grab a cat, drop somewhere else, act like it's fine..."
                a "Yeah. Now.... uh... they just left me, soo..."
                a "I think, first mission of today! Find Mila!"
                k "Actually, that calico cat seems... familiar. Is it whom i think it is?"
                j "HEEEEEY It's me!"
                k "Of course it's her. Guess my sights still as good as ever."
                a "Yeah, but Juju is easy to see, it's unfair."
                k "Woah, food. Was this always there?"
                "*Bites on some food*"
                $ hunger_lv = 0
                j "Hey, leave some for me!"
                k "*munch munch*"
                j "*also eating*"
                a "Hey... uhh.... you're all alright?"
                a "*Also starts eating*"
                k "I'm better now. Is everyone fine? Artur, are you better?"
                $ artur_rl += 1
                a "Sure i am, hehe!"
                k "Sooooo?"
                a "What? I am ready for whatever!"
                j "Yeahhh, let's find the rest!"
                k "All those things happening, i can't understand."
                k "Why? \nOr how?"
                k "I can only wonder about everything. All things happen so quickly, and.."
                j "We are quicker, surely! Isn't it, Artur?"
                a "Yeah!"
                k "Thanks, guys. You're so fast sometimes i can barely keep up."
                $ artur_rl += 1
                $ juju_rl += 1
                a "No worry! Now, can we get moving already!"
                "*He walks away quickly on his feet.*"
                j "Hey, i think we should follow him."
                j "ARTURRRR WERE ARE YOU GOING!?!?"
                a "*from a distance* THERES A FESTIVAL!"
                k "STOP SCREAMING THE BOTH OF YOU!"
                k "Thank you!"
                j "You're welcome!!"
                a "Ahhh can we just move already?"
                j "You're impatient, okay."
                j "We are going now!"
                a "I HOPE SOOOO-"
                k "CALM DOWN-"
                j "Eh... Never change, Artur. Never change."
                $ chaos_lives_on.grant()
                $ check_rl_achievements()
                jump festival_side_b

label detourpt1:

    $ discord.update(state=_("Finding a way into the festival"), details=_("Act 3/4 - Across Our Lovely Reverie"))

    k "Hm."

    k "What are we missing?"

    a "That kiddo."

    j "Lynx? He's... Where's him?"

    m "..."

    v "Are you looking for this one?"

    "*She comes, dragging Lynx in, while visibly both are shy to enter.*"

    k "That was quick."

    m "They do a good pair."

    k "You and Artur too, Mila."

    a "You and Juju as well. Everyone gets a pair!"

    l "*rethinking life choices*"

    v "*looking away*"

    m "Uh...."

    a "*grinning*"

    j "*frozen*"

    k "I.. okay."

    menu optional_name:
        "ViviLynx is the best pair":
            $ pairing_l_v = True
            $ unbiased_shipper.grant()
        "MilArtur could give us some fun":
            $ pairing_m_a = True
            $ chaotic_match.grant()
        "JujuKat is definitely the best":
            $ pairing_k_j = True
            $ inseparable_duo.grant()
        
    k "I guess we should just talk about something else."

    k "I mean...."

    k "I don't mind, but..."

    l "I'm meant to be the matchmaker, you know?"

    l "Am i fired from my job now?"

    k "What job?"

    l "Matchmaker?"

    k "Is that even a real job...."

    l "I lead people into treasures i cannot possess, and i do it perfectl-"

    k "Your biggest treasure is by your side, now stop yapping!"
    $ vivienne_rl += 1

    v "I.. i am?"
    $ vivienne_rl += 1

    l "The concept of perfection only belonging to a god is flawed solely due to your existence. *nuzzles on vivienne*"
    $ vivienne_rl_lynx += 1

    v "WHA- OKAY I GET IT AAAAAAH-"
    $ vivienne_rl_lynx += 1

    v "*melts into the nuzzles*"
    $ vivienne_rl_lynx += 1

    k "And you, Artur?"

    a "*nuzzling into Mila fluffy fur*"

    m "I like it."

    "Before you speak, you see Juju nuzzling on your fur."

    k "Aah... this is nice."

    j "I know..."

    j "Can we all rest now?"

    k "Yeah, we can... *melting into the affection*"

    jump headcount


label festwalk:

    $ discord.update(state=_("Walking with the shy kids"), details=_("Act 3/4 - Across Our Lovely Reverie"))

    k "So, Vivienne."

    k "...."

    k "Actually, no idea of what to say or ask."

    l "*listening*"

    k "Don't fall back, Lynx. I know when you're feeling off by now."
    $ lynx_rl += 1

    v "At this rate you're gonna be our therapist, Katie. Knowing what every person feels or thinks..."
    $ vivienne_rl += 1

    k "You too, Vivi. Lynx is a little like you, but he's more quiet, whereas you're more openly shy."

    l "What? I... I just try to keep myself grounded..."

    v "You didn't say she lied."

    l "....hey!"

    k "You two..."

    k "I know you two will be good friends. I know it."

    v "I hope so. I need some now that i am... a cat."

    l "I still don't understand how we became this. But, hey, for once, no homeworks or jobs, just meow meow."

    k "Are we close to the festival?"

    v "A little closer."

    k "Eh. This is such a interesting thing to pass the time."

    l "Yeah."

    l "Do you know where are the others?"

    k "By the logic, possibly going there too."

    l "...Do we really still believe in logic?"

    l "But, i guess that we must try. Anyone has a better idea?"

    v "No, i guess."

    l "Me neither."

    if pairing_m_l == False:
        k "Can you two not have the same thoughts every minute?"
        k "It looks like telepathy but useless."
        $ vivienne_rl_lynx += 1
        v "Hey, i'm not having the same thoughts as him!"
        $ vivienne_rl += 1
        $ lynx_rl += 1
        l "*meows loudly*"
        v "*meows louder*"
        k "Love is in the air..."
        l "AAAAAAAAAAAA-"
        $ vivienne_rl_lynx += 1
        "*Lynx nuzzles into Vivienne anyways.*"
        k "Too early to say i have a favorite du-"
        $ vivienne_rl += 1
        l "For once my efforts are not too little, too late."
        v "Uhhhhh i don't know."
    else:
        k "Hey, you two have the same thought-"
        "*Lynx bumps Vivienne into you*"
        k "EH-"
        v "LYNX!"
        $ vivienne_rl += 1
        l "You two match."
        v "TOO EARLY TO PLAY MATCHMAKER-"
        $ vivienne_rl += 1
        l "IT'S NEVER TOO EARLY FOR LOVE!"
        k "AAAAAAAAAA-"
        k "Hey, she's cute at least."
        $ lynx_rl += 1
        $ vivienne_rl += 1
        l "See? No matter where, no matter how, no matter when, i will be a professional cupid."
        v "Uhhhhh i don't know."
        $ pairing_k_v = True
        $ professional_cupid.grant()

    k "Anyways, uh...."

    k "Let's search the res-"

    k "IS THAT JUJU BEING TAKEN AWAY??"

    call act3_rescue_sequence

    if juju_rescued and mila_rescued and artur_rescued:
        $ nobody_left_behind.grant()
    elif not juju_rescued and not mila_rescued and not artur_rescued:
        $ too_slow.grant()
    $ check_rl_achievements()

    k "Alright EVERYBODY SQUARE UP, WE NEED TO RECOUNT!!"

    jump headcount

label act3_rescue_sequence:
    $ juju_rescued = False
    $ mila_rescued = False
    $ artur_rescued = False

    menu (time=3.0, timeout="act3_juju_rescue_timeout"):
        "Reach for Juju!":
            $ juju_rescued = True
        "Keep moving!":
            pass

    k "Alright, you're safe."
    "Lynx is meowing loudly at someone. You can tell he's ready to go on someone's neck"
    j "Thanks guys. They were going to take me home."
    k "Lynx, take care of her..."
    k "Oh. Is that who i think it is?"
    k "VIVIENNE, GET EM!"
    jump act3_rescue_mila

label act3_rescue_mila:
    menu (time=3.0, timeout="act3_mila_rescue_timeout"):
        "Reach for Mila!":
            $ mila_rescued = True
        "Keep moving!":
            pass

    k "I think we got her. Vivienne?"
    v "She's safe. *distracted whoever was taking Mila.*"
    v "Why is everyone going in the same direction?"
    m "They were mostly same family. Artur is around there..."
    m "There he is!"
    k "Vivienne, take care of her. I will get him."
    jump act3_rescue_artur

label act3_rescue_artur:
    menu (time=3.0, timeout="act3_artur_rescue_timeout"):
        "Reach for Artur!":
            $ artur_rescued = True
        "Keep moving!":
            pass

    return

label act3_juju_rescue_timeout:
    $ juju_rescued = False
    k "Ugh. Juju, i will find you."
    l "I can find where they are taking her. I don't know for how long."
    k "Do it. Follow them, scare them out, whatever, just get Juju back."
    k "And there is Mila. I just need to focus and take her..."
    jump act3_rescue_mila

label act3_mila_rescue_timeout:
    k "Agh, I WILL GET YOU!"
    v "Focus on Artur, Katie. I am ready to get her."
    k "I can't focus..."
    k "...But i must. Artur, here i come!"
    $ mila_rescued = False
    jump act3_rescue_artur

label act3_artur_rescue_timeout:
    $ artur_rescued = False
    k "........"
    k "Come on."
    k "....I... why?"
    k "I gotta keep on trying."
    k "I need a recount."
    
    return

label outcast:

    $ discord.update(state=_("Left Behind (As Lynx)"), details=_("Act 3/4 - Across Our Lovely Reverie"))

    scene cchla_end_corridor with Fade(0.5, 1.0, 1.0, color="#fff")
    with Pause(3)

    $ lynx_pov = True

    l "I..."

    l "Why didn't..."

    l "Ugh."

    l "As always."

    l "As i expected."

    l "They are no heros, after all."

    l "If i close my eyes, maybe i will leave this."

    "*You start roaming aimlessly.*"

    scene black with dissolve
    with Pause(2)

    show text _("???? time later, somewhere else...")
    with Pause(3)
    
    hide text with fade

    scene ccen_side with fade

    l "The roses are pretty. I wonder if i could ever have gifted this to someone."

    menu aaaa:
        "But to whom?"
        "Mila":
            $ discord.update(state=_("Playing Rose Roulette"), details=_("Act 3/4 - Across Our Lovely Reverie"))
            l "Despite everything, i wanted just to..."
            l "...understand why i was said i was loved..."
            l "...and only received violence instead."
            l "Maybe this is the only love im worthy of."
            l "But can i say anything at all when i was insanely devoted.."
            l "Blindly worshipping an stupid attempt at love?"
            "*You see seven rose petals and one lily petal, hidden among eight covered places.*"
            "Lynx mixes them until even he cannot tell which is which."
            $ roulette_petals = ["rose"] * 7 + ["lily"]
            $ renpy.random.shuffle(roulette_petals)
            $ lynx_lily_drawn = False
            $ safe_petals_eaten = 0
            $ roulette_saturation = 1.0
            show expression Transform("ccen_side", matrixcolor=SaturationMatrix(roulette_saturation)) as roulette_background
            while safe_petals_eaten < 4 and not lynx_lily_drawn:
                l "Pick one."
                $ petal_index = renpy.display_menu([(str(i + 1), i) for i in range(len(roulette_petals))])
                $ chosen_petal = roulette_petals.pop(petal_index)
                if chosen_petal == "lily":
                    $ lynx_lily_drawn = True
                    $ roulette_saturation = 0.08
                    show expression Transform("ccen_side", matrixcolor=SaturationMatrix(roulette_saturation)) as roulette_background with dissolve
                    "*A lily petal.*"
                    l "..."
                    $ a_petal_too_far.grant()
                    show sunset_petal_effect
                    l "The sunset looks pretty today."
                    l "I guess, finally everyone can be happy."
                    l "And so can i be free, at last."
                    "The sunset settles over the flowers. Lynx watches it fade without a word."
                    l "So if anyone said the words i ever longed for.."
                    l "It wouldn't matter now, i guess."
                    l "But this sunset is pretty, so I will keep watching it."
                    jump festival_side_c
                else:
                    $ safe_petals_eaten += 1
                    $ roulette_saturation = max(0.28, 1.0 - safe_petals_eaten * 0.18)
                    show expression Transform("ccen_side", matrixcolor=SaturationMatrix(roulette_saturation)) as roulette_background with dissolve
                    "*A rose petal.*"
                    "Choose another covered place to discard. Its petal stays hidden."
                    $ discard_index = renpy.display_menu([(str(i + 1), i) for i in range(len(roulette_petals))])
                    $ discarded_petal = roulette_petals.pop(discard_index)
                    if safe_petals_eaten < 4:
                        $ renpy.random.shuffle(roulette_petals)
            if safe_petals_eaten == 4:
                "Four rose petals. Only now do you know that you made it through."
                $ defying_fate.grant()
                show sunset_petal_effect
                "The sunset settles over the flowers. Lynx watches it fade."
                $ discord.update(state=_("Won Against Death (As Lynx)"), details=_("Act 3/4 - Across Our Lovely Reverie"))
            hide sunset_petal_effect
            hide roulette_background with dissolve
            jump poor_fix
        "Vivienne":
            l "If she is who i think she is, i would love to hand her this."
            l "Maybe in another life."
            l "But why do i bother to-"
            "*psssst*"
            menu poor_fix:
                "*You hear some rustling behind you.*"
                "Who are you??":
                    "It's me!"
                "Huh?":
                    "Found you!"
            $ discord.update(state=_("Falling in Love Once More (As Lynx)"), details=_("Act 3/4 - Across Our Lovely Reverie"))
            l "EH-"
            v "Sorry! It's me!"
            v "So, uh..."
            l "This was... unexpected...?"
            v "....*blushing*"
            l "What...? *blushes too*"
            $ vivienne_rl_lynx += 1
            l "Uh, let's... walk?"
            v "Y-yeah..."
            $ vivienne_rl_lynx += 1
            l "Why didn't you follow them too?"
            v "...They are so well tight, it's... strange to try to barge in."
            v "Plus, i thought you actually be with them."
            l "I wanted, but..."
            v "I see. Don't worry, i can stay with you, if.. if you want."
            menu last_stand:
                "I..."
                "I want, yeah.":
                    $ vivienne_rl_lynx += 1
                "I NEED it, desperately.":
                    $ vivienne_rl_lynx += 2
                    v "Woah."
            v "Sure, i can give it...? I guess."
            l "You're cute. I like this."
            $ vivienne_rl_lynx += 1
            v "...I..."
            "*You nuzzle gently on Vivienne.*"
            $ vivienne_rl_lynx += 1
            v "You're warm... and clingy..."
            v "But i like it."
            "*You rest a little by her side*"
            $ vivienne_rl_lynx += 1
            l "Can i rest for a moment? I.."
            v "Sure.. I get it."
            "*She curls up on you.*"
            $ vivienne_rl_lynx += 1
            menu:
                "Why me, Vivienne?":
                    $ vivienne_rl_lynx += 1
                    v "..."
                "*Stay silent.*":
                    pass
            v "You think so low of yourself."
            menu:
                "And so does you.":
                    $ vivienne_rl_lynx += 1
                "Yeah, i know.":
                    pass
            v "You always have the answers on your tongue."
            l "I... okay, thank you, maybe. I'm tired, so..."
            l "*yawns and cuddles onto her.*"
            $ vivienne_rl_lynx += 1
            "*And thus, you take a nap, exhausted mentally and physically.*"
            $ love_at_last.grant()
    return

label festival_side_a:

    #this route has everyone alive

    scene cg1 with fade

    $ discord.update(state=_("In The Flower Festival"), details=_("Act 3/4 - Across Our Lovely Reverie"))

    k "Heeey."

    j "Heyyyyy."

    l "Heyyyyyyyyy."

    m "Heyyyyyyyyyyyyy."

    a "*From a distance* HEEEEEEEEEEEEEEEEEY-"

    v "SOMEONE STOP THIS RUNAWAY CAT-"

    v "Wow-"

    v "He's quick! And he nearly started a fire!"

    m "Found him."

    k "What the cat doin?"

    j "It's time to shine-"

    k "PLEASE NO-"

    l "PLEASE YES-"

    k "HEY WHY YOU WANT CHAOS-"

    l "I WANT BECAUSE I WANT-"

    a "REEEEEEEEEEEEEEEEE" with vpunch

    k "AH-"

    k "Okay, now everyone is here?"

    j "I can assure it is. Headcount time!"

    j "Katie, Juju, Lynx, Mila, Artur, Vivienne, yeah, everyone here!"

    j "Let's play for a minute or two, then we see what to do!"

    l "A nice way to distract, surely."

    scene black

    show text _("Some minutes later..")
    with Pause(3)
    
    hide text with fade
    
    a "And now, let's all begin to have some food and rest!"

    jump headcount

label festival_side_b:

    #this route has mila, vivienne and lynx dead

    $ discord.update(state=_("In The Flower Festival"), details=_("Act 3/4 - Across Our Lovely Reverie"))

    scene cg1 with fade

    k "Hey! We are here."

    k "Finally. This walk is tiring. You two are pretty energetic, huh."

    a "Yeah, whatever. We did it!"

    if mila_rl <= 3:
        $ mila_dead = True

    k "Question is, what we do now? Is there food?"

    j "Most possibly yeah! It's a banquet!"

    k "Okay, i got it."

    "*You feel a weird feeling, like a knot in your neck.*"

    k "I need water."

    "*Artur quickly finds some water. Pretty agile!*"

    if lynx_rl <= 3:
        $ lynx_dead = True

    k "Thanks! *sipping on some water pot he found*"

    j "So, any ideas? Food?"

    k "Uhhh, food seems nice i guess."

    j "Hmmmmmm."

    k "Any ideas of what to do now?"

    if vivienne_rl <= 3:
        $ vivienne_dead = True

    a "Hm.... they won't take us again, no?"

    "*Someone caresses Katie, but quickly looks at some flowers*"

    k "I'd say we are safe."

    k "Anyways, any idea of what to do?"

    k "No. *Looking at some flowers*"

    j "Hm. They're pretty."

    a "I need to take one to..."

    j "Juju!"

    if pairing_a_j == True:
        a "Okay calm down!!!"
        j "I am calm!!"
        a "I'm going to give a flower to you!"
        j "I knew you would take the courage."
        a "HEEEEEEEEEEY-"

    a "I..."

    j "Wait..."

    a "Wait a minute..."

    if mila_dead or lynx_dead or vivienne_dead:
        a "Now that you mention..."
        a "This feels empty."
        a "I am missing something."
        a "I'm surely missing something."
        a "But what?"
        j "WHERE ARE THEY???" with vpunch
        k "Oh."
    else:
        a "Oh, thanks, the stragglers finally caught up!"

    k "We need a headcount, quick."

    a "Okay..."

    "After some seconds, and thoughts..."

    jump headcount

label festival_side_c:

    #this route has lynx/vivi dead

    $ discord.update(state=_("In The Flower Festival"), details=_("Act 3/4 - Across Our Lovely Reverie"))

    scene cg1 with fade

    $ lynx_pov = False

    k "Hey Ju!"

    a "HEEEY-"

    j "Alright alright, I'm here first."

    m "Guess we know who's the quicker cat now."

    a "Not funny!"

    $ lynx_dead = True

    m "I think it is."

    j "Wooo, what can you do now? Lose another race?"

    "*She looks around*"

    m "So much food. I will taste everything."

    k "Ain't this a flower festival? Why so many food?"

    m "Silly, food is better than flowers."

    m "They use food as a bait, and the flowers so they stay."

    k "Makes sense... Makes sense..."

    m "Did they even put food from us?"

    m "Possibly. Some of them care about us."

    $ vivienne_dead = True

    a "Yeah. *already munching on food*"

    a "Very high quality, that i can tell."

    j "Okay okay, check this what i found!"

    j "A bunch of cat food!"

    k "Okay, now this is fun."

    a "Oh boy, eat what you can buffet?"

    a "And i just got started."

    m "Calm down Artur. It's fine."

    k "I... Yeah. i had a weird feeling, but i guess i can just eat and..."

    k "..."

    "You start munching into the food."

    m "...You fine Kat? You look weird."

    k "I'm hungry, don't worry, i am better now. *eating*"

    jump headcount


label headcount:

    $ check_rl_achievements()

    k "Ugh."

    k "Tomorrow will be a long day."

    k "I can't... *you fall asleep, tired.*"

    scene black with dissolve

    show text _("Act 3 Finished.") with dissolve
    with Pause(3)
    hide text

    show text _("Act 4 - In Our Final Elegy") with dissolve
    with Pause(3)

    return


# ACT 4 PROTOTYPES BELOW. Leave them alone while finishing Act 3.
# Next: achievements and discord rpc updates for act 3.


label a_dreamy_requiem:

    $ lynx_pov = True

    scene black with fade

    $ mila_event = True

    "You feel a weird feeling."

    "You see Mila with a flower."

    "Is that a lily?"

    scene expression Transform("cg1", matrixcolor=SaturationMatrix(1.0) * BrightnessMatrix(0.0)) as requiem_bg

    l "Mila, NO!"

    "But it was too late."

    l "Mila, SPIT IT, SPIT-"

    m "Why?"

    l "Didn't you read my message that day?? ITS TOXIC, GET IT OUT!"

    "*Mila rushes to spit it out*"

    l "Okay, uh, come on, its.... Its lethal!"

    l "I dont think anyone can hear us."

    m "I want to believe this is...."

    l "Keep believing, then! Why didnt you heed my warning!"

    m "{cps=28}I....{/cps}"

    m "{cps=26}I don't know... L-Lynx.{/cps}"
    $ mila_rl_lynx = 0

    m "{cps=24}It just... just seemed nice. And pretty.{/cps}"
    $ mila_rl_lynx = 1

    show expression Transform("cg1", matrixcolor=SaturationMatrix(0.75) * BrightnessMatrix(0.0)) as requiem_bg with dissolve
    m "{cps=22}I was walking and some student put it on my head..{/cps}"
    $ mila_rl_lynx = 2

    m "{cps=20}And gosh, i looked pretty.{/cps}"
    $ mila_rl_lynx = 4

    show expression Transform("cg1", matrixcolor=SaturationMatrix(0.5) * BrightnessMatrix(0.0)) as requiem_bg with dissolve
    m "{cps=18}For once... i understand why did you say i made you feel alive.{/cps}"
    $ mila_rl_lynx = 6

    m "{cps=16}But it's ironic, isn't it?{/cps}"
    $ mila_rl_lynx = 8

    show expression Transform("cg1", matrixcolor=SaturationMatrix(0.25) * BrightnessMatrix(0.0)) as requiem_bg with dissolve
    m "{cps=14}In the end... I am just... #my. Just another...{/cps}"
    $ mila_rl_lynx = 10

    l "Stop! You're... Come on, "

    m "{cps=12}This is so quick. Am i such a fragile doll?{/cps}"
    $ mila_rl_lynx = 20

    "You nuzzle into her. Desperately."
    $ mila_rl_lynx = 30

    m "{cps=10}No, i cant, dont give up..{/cps}"
    $ mila_rl_lynx = 40

    m "{cps=9}Despite everything, you still remain here. You're so stubborn, Lynx. Hehe. I always loved this about you.{/cps}"
    $ mila_rl_lynx = 50
    
    show expression Transform("cg1", matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(0.0)) as requiem_bg with dissolve
    m "{cps=8}I didn't realize who it was at first...{/cps}"
    $ mila_rl_lynx = 60

    m "{cps=7}But deep down...{/cps}"
    $ mila_rl_lynx = 70

    m "{cps=6}As you said...{/cps}"
    $ mila_rl_lynx = 80

    m "{cps=5}You'd always find me.{/cps}"
    $ mila_rl_lynx = 100

    show expression Transform("cg1", matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.05)) as requiem_bg with Dissolve(1.0)
    "You are tearing your mind apart, as you keep on trying to ground yourself in her."
    $ mila_rl_lynx = 200

    show expression Transform("cg1", matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.1)) as requiem_bg with Dissolve(1.0)
    "You don't care about your omission, her errors, on the end..."
    $ mila_rl_lynx = 300

    show expression Transform("cg1", matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.15)) as requiem_bg with Dissolve(1.0)
    "You just have a single question."
    $ mila_rl_lynx = 400

    show expression Transform("cg1", matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.2)) as requiem_bg with Dissolve(1.0)
    l "May I Love Again? MILA?"
    $ mila_rl_lynx = 500

    show expression Transform("cg1", matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.25)) as requiem_bg with Dissolve(1.0)
    m "{cps=4}So... stubborn...{/cps}"
    $ mila_rl_lynx = 1000

    show expression Transform("cg1", matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.3)) as requiem_bg with Dissolve(1.0)
    m "{cps=3}But...{/cps}"
    $ mila_rl_lynx = 2000

    show expression Transform("cg1", matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.35)) as requiem_bg with Dissolve(1.0)
    m "{cps=2}Just like they said..{/cps}"
    $ mila_rl_lynx = 3000

    show expression Transform("cg1", matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.4)) as requiem_bg with Dissolve(1.0)
    m "{cps=1}I..{/cps}"
    $ mila_rl_lynx = 4000

    show expression Transform("cg1", matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.45)) as requiem_bg with Dissolve(1.0)
    m "{cps=1}...love...{/cps}"
    $ mila_rl_lynx = 5000

    show expression Transform("cg1", matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.5)) as requiem_bg with Dissolve(1.0)
    m "{cps=1}...you.{/cps}"
    $ mila_rl_lynx = 9999

    "And then, there was none."

    $ mila_dead = True

    menu musa_mortua:
        "You see the lily by her side."
        "Eat the lily.":
            jump heaven
        "Eat the lily.":
            jump heaven
        "Eat the lily.":
            jump heaven
        "Eat the lily.":
            jump heaven
        "Eat the lily.":
            jump heaven
        "Eat the lily.":
            jump heaven
        "Abandon her":
            $ not_my_burden.grant()

    l "I... i.... aaaah!"

    "You run away."

label at_worlds_end:

    scene black with dissolve 
    with Pause(2)
    
    show text _("Without love or hope, the Angel stands at the World's Edge")
    with Pause(3)
    hide text

    show text _("At heaven's gate, we stand alone, as our pleas, inevitably, go unheard.")
    with Pause(3)
    hide text

    # l "Artur, Mate. Eh, my heart fails to comprehend... Ah, my time is ticking down."

    l "A hope like ours won't help me now."

    a "So go on and fight me, that's what you do best."

    a "I preferred when you didnt have a name. after all, you always hide..."

    l "Says the one who thinks everyone must bow to him."

    a "You're just envious, kid. Just because you were always in the shadows of someone."

    l "SHUT THE FUCK UP!"

    scene cchla_end_corridor with Fade(0.5, 3.0, 2.5, color="#fff")
    with Pause(3)

    l "So, have you found someone to fight for yet? Buddy."

    "Artur moves before you can react."

    a "What are you doing, 'Lynx'? Just me, and you, for what?"

    menu whywedointhis:
        "Fight":
            pass

    a "No! You were meant to be a friend! Why?"

    l "Mila? I can hear you somewhere! Join me in our last dance!"

    a "You hide in the shadows of your sins... You... You know #### doesn't care, right?"

    menu whywedointhis1:
        "Fight":
            pass

    l "Forgive me, #### for i had a dream."

    a "What's the point of all of this?"

    a "You're losing your already lost mind!"

    l "Come and find me, Mila. Put me out of this suffering and let your love tear me apart."

    menu whywedointhis2:
        "Fight":
            pass
        
    a "...."

    l "...."

    l "We could have been friends, but instead, you overlooked me like everyone."

    l "And i thought you'd be a saviour..."

    menu whywedointhis3:
        "Fight":
            pass

    a "I want to understand, actually. Why?"

    a "WHY?"

    l "These sweet insticts ruined my life..."

    menu whywedointhis4:
        "Fight":
            pass
    
    a "I still remember when you found us. You looked like a lost child."

    a "You wanted to love, but..."

    l "..."

    a "Don't back off now, coward! That's why you never got what you wanted!"

    menu whywedointhis5:
        "Fight":
            pass

    a "I wonder. How things have fallen out of what we expected."

    a "We had a dream..."

    m "*Fight for me, Lynx!*"

    menu whywedointhis6:
        "Fight":
            pass

    call screen confirm(_("Give up? You cannot keep fighting forever."), Return(True), Return(False), no_enabled=False)

    $ angel_at_worlds_edge.grant()
    
    "*The wind rustles once more, as someone finally falls.*"

    a "You... were harder than i though. But... not hard enough."

    a "You deserve this rest, Lynx. Sleep... well."
    
    $ lynx_dead = True

    #credits maybe


label heaven:

    scene black with dissolve
    with Pause(2)

    show text _("In your heaven, I rest.")
    with Pause(3)
    hide text with dissolve

    show text _("In your heaven, I SHALL rest...")
    with Pause(3)
    hide text with dissolve

    show text _("Act 749189472148 C&*#PLETE")
    with Pause(3)
    hide text with dissolve
    $ discord.update(state=_("Dead."), details=_("???????"))

    $ golden_lily.grant()

    show text _("Act ???? - a!Ç^)_.")
    $ renpy.force_autosave()

    with Pause(3)
    hide text with dissolve

    #credits? then this.

    jump love

label love:
    ",,,,,,,,,,,,,,,,,,,,,,,,,"

    ",,,,,,,,,,,,,,,,,,,,,,"

    ",,,,,,,,,,,,,,,,,,,"

    ",,,,,,,,,,,,,,"

    ",,,,,,,,,,"

    ",,,,,,,"

    $ runtime_error.grant()

    python:
        raise RuntimeError("Lynx")

    call screen faux_error_preview("Lynx")

    call screen faux_error_preview("Mila")

    call screen faux_error_preview("Vivienne")

    call screen faux_error_preview("Artur")

    call screen faux_error_preview("Juju")

    call screen faux_error_preview("Katie")

    return