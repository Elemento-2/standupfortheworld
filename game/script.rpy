# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define M = Character("MC")
image MC neutral = "MC neutral.png"
define M_nvl = Character("MC",kind=nvl,image="MC neutral.png")
define F_nvl=Character("FMC", kind=nvl)


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.
    scene black
    play sound "audio/layerexp1.mp3" loop
    scene bg club
    #club name is laugh goblins
    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show MC neutral with dissolve

    # These display lines of dialogue.
    M "Hello dear laugh goblins"
    M "I wanna start by asking you a question"
    M "You guys know what the difference between a bodybuilder and a gay dude is? "
    M " Both get their ass squeezed by other dudes"
    M "only the bodybuilder feels pain cause of the needle holes"
    M "Since you liked that gay joke here’s another one."
    M "A doctor hands a just delivered baby to the father and says, “It’s a gay boy”"
    M " how can you tell asked the father"
    M " doc says “when I hit him on the back he moaned”"
    M "Let’s move on from the gay jokes, those were just testers for me to judge the crowd and I have to say you guys are fantastic."
    #audience
    M "I would love to sing a song for you, but I am literally the only person on earth worse than Yoko ono as hard as that is to believe"
    M ". I’ll demonstrate so close your ears, wait don’t actually close your ears, maybe just one ha-ha. OK, here we go, “I am the waaalru-{i}voice crack{i}-us"
    M "See I told you"
    M "At the age where everyone wants to become an astronaut, I wanted to be  God"
    M "don’t take that in a narcissistic way, I only wanted to do things that were innocent"
    M "totally not stg like flooding the whole city so I could skip school, I actually wanted to blowup the school…. "
    M "While the language bitch was inside"
    M "God I hated that hag"
    M "I also wanted some smaller stuff, like a batmobile to go to school"
    M "even in my purest imagination I couldn’t escape that hellhole did I"
    M "I also wanted to summon confetti whenever I wanted"
    M "like math teacher got cancer so class is cancelled and POP- in celebration of not having class."
    M "I actually wish some confetti popped now"
    #narration, pop
    M "WHA-"
    #audience
    #M "That guy must have pulled a prank on me, I better play it off"
    
    M "All the white girls on tiktok, in the confetti paper there’s no black colored ones, we should do stg about that."
    #Audience member: A black guy stole them probably
    M "This moron"
    M "maybe he’s with you mum right now"
    M "mum joke in the big 25 don’t really have a place do they"
    M "you know what would be crazy if it actually happened, me getting matched on a dating site with an attractive woman"
    M "what can I say the economy is rough nowadays"
    M "Also climate activists’ cars breaking down as they start them"
    M "or a panda in a zoo moonwalking"
    M "Alright guys that’s my time, you’ve been fantastic thank you very much and see you soon"
    M "have AN good night"


    nvl_narrator "Matched with FMC"
    M "match huh"
    M "I better not mess this up"
    menu:
        "hii >w<":
            M_nvl "hii >w<"
            F_nvl "hii uwu"
        "Hey beautiful":
            M_nvl "Hey beautiful"
            F_nvl "Hey handsome"
        "sup":
            M_nvl "sup"
            F_nvl "sup"
    M_nvl ""
    F_nvl ""
    M_nvl ""
    F_nvl ""
    M_nvl ""
    F_nvl ""
    M_nvl ""
    F_nvl ""
    M_nvl ""
    F_nvl ""
    M_nvl ""
    F_nvl ""
    M_nvl ""
    F_nvl ""
    M_nvl ""
    F_nvl ""
    

    
    
    
    M "this hard"
    '''
    menu:
        "Kill yourself":
            "Goodbye everybody"
        "Kill me":
            "You deserve it"
    '''
    stop sound

    M "Where is your motivation"

    # This ends the game.

    return
