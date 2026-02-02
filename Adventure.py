print("Before beginning this adventure, please answer a few questions to make the story more immersive.")
first_name = input("First name: ").capitalize()
last_name = input("Last name: ").capitalize()
color = input("Favorite color?: ").lower()
yum = input("Favorite snack?: ").lower()
evil_alien = input("LEAST favorite animal (singular): ").lower()
eat_it = False
pole_dancing = False

print(" ")
print(f"You have just finished business on planet Linexx 91. Walking into the docking station you find your spaceship. A sigh of relief escapes you as you find no scratches on its beautiful {color} paint. It's just as sound as you left it.")
print("Unlocking the doors you walk inside, heading straight for your little navagation room. You sit down in front of the main computer. The ship's polite robotic voice greets you.")
print("...")
import time
time.sleep(2)
print("'Hello. Please enter your password to activate the system drive.'")
password = input("Password: ")
if password.lower() == 'valley forge' or password.lower() == 'valleyforge' or password.lower() == 'valley_forge' or password.lower() == 'valley-forge':
    print("The computer considers your particular password.")
    print("'As long as you promise to not steal any important documents I'll let you drive.' It chuckles.")
elif password.lower() == 'mellon' or password.lower() =='friend':
    print("The computer considers your particular password.")
    print("'Well Mithrandir, YOU shall pass, but be wary in these mines- they have long hosted a foul demon.' It chuckles.")
elif password.lower() == '12345':
    print("The computer considers your particular password.")
    print("'12345? Thats amazing, I've got the same combination on my luggage.' It chuckles.")
elif password.lower() == 'kronos':
    print("The computer considers your particular password.")
    print("'Come to save the day again, Mr. Incredible?' It chuckles.")
elif password.lower() == 'hellothere' or password.lower() == 'hello there' or password.lower() == 'hello_there' or password.lower() == 'hello-there':
    print("The computer considers your particular password.")
    print("'General Kenobi. You are a bold one.' It chuckles.")
elif password.lower() == 'password':
    print("The computer considers your particular password.")
    print("'So creative, Captain...' It chuckles.")
else:
    print(" ")
print("The computer accepts your password. The machinery in the desk in front of you begins to hum warmly as it turns on.")
print("...")
import time
time.sleep(2)
print(f"'Welcome aboard, Captain {last_name}. How was your stay on Linexx 91?'")
stay = input("Was it GOOD or BAD?: ")
if stay.lower() == 'good':
    print(" ")
    print("You describe your experiance as a decent one. With a smile in its voice, your computer says, 'Very glad to hear it Captain.'")
elif stay.lower() == 'bad':
    print(" ")
    print("You describe what a terrible time you had. With a frown in its voice, your computer says, 'Sorry to hear that Captain... Better luck for next time.'")
elif stay.lower() == 'horrible':
    print(" ")
    print(f"'Horrible?,' scoffs the computer, 'Stop being dramatic, {first_name}. It was just a visit to your grandmothers... I know she loves it when you visit, I receive all of her calls before your phone does you know.")
elif stay.lower() == 'great':
    print(" ")
    print("'Great? So glad to hear that! Remind me to program the ship's oven to cook some celebratory cookies after our next trip.'")
else:
    print(" ")
    print("'Well, at least it sounds like it went better than last time! I'll never be able to get those dentures out of my fuel tank... Speaking of which-'")
import time
time.sleep(2)

#fuel time?
print("'My system indicates that you are almost out of fuel. But there is enough to reach your next destination on planet Seeplos 98...'")
import time
time.sleep(1)
print("'Would you like to stop at a fuel station before setting the navagation drive?'")

maybe_gas = input("YES/NO: ")
while maybe_gas.lower() != 'yes' and maybe_gas.lower() != 'no':
    print(" ")
    print("If the computer could give you a confused look it would. It repeats the question.")
    maybe_gas = input("YES/NO: ")

if maybe_gas.lower() == 'yes':
    print(" ")
    print("The desk hums again as the main screen shows a map. The GPS (Galaxy Positioning System) automatically rearranged to have a stop at the nearest fuel station before setting the course to Seeplos 98.")
    import time
    time.sleep(2)
    print("The metal under your chair begins to vibrate, and you feel a jolt as the weight of the ship begins to leave the ground. In a flash clouds flying past, and g-force pulling hard on your body, you leave the atmosphere.")
    print("A chiding tone emulates in the computer's voice as it says,'...Please buckle in. You never know what can happen while traveling in hyperspace.'")
    
    buckle = input("Buckle in? YES/NO: ")
    while buckle.lower() != 'yes' and buckle.lower() != 'no':
        print(" ")
        print("That wasen't a yes or no. Do you buckle in or not?")
        buckle = input("Buckle in? YES/NO: ")

    if buckle.lower() == 'no':
        buckle = False
        print(f"The computer huffs. 'I suppose you are the Captain. Do as you will, {first_name}.'")
        import time
        time.sleep(2)
        print("...")
        print("Now you can only see a starry black through your windows. There is a low warping noise from the engines as the ship prepares to make the jump to the fueling station.")
        print("The tiny stars become smudged lines as the ship leaps forward with a loud warble.")
        print("Having not buckled, you sway in your seat as the ship makes the jump. Your years of experience in space keeps you in your seat, however, and you let out a shout of thrilled excitment as you feel the g-force throw you around.")
        print(f"The ships voice turns sour at your hoots. 'Someday, you'll regret not buckling in, Captain {last_name}... My data indicates that the most space accidents happen when the recipients aren't buckled.'")
        rude_boi = input("How do you respond? RUDE/IGNORE/KIND/OTHER: ")
        if rude_boi.lower() == 'rude':
            print(" ")
            print("You rebuke the computer for telling you what to do (and for it's sour tone). After all, your spaceship, your decision. ")
            print(f"'Sorry, Captain {last_name}.' the computer apologises.")
        elif rude_boi.lower() == 'ignore':
            print(" ")
            print("You ignore the overly worried computer and continue enjoying the ride.")
        elif rude_boi.lower() == 'kind':
            print(" ")
            print("You thank the computer for its concerns, but you insist that you are capable of handling yourself.")
            print(f"'Alright Captain {last_name}. I trust your judgement.' says the computer.")
        elif rude_boi.lower() == 'other':
            print(" ")
            print("While discussing the merits of NOT wearing a seatbelt the computer brings up that all too worn out argument; the one where 'if all your friends were to jump off the main bridge of a ship, would you follow'. You tell the computer that since you are the Captain you literally OWN the main bridge of the ship.")
            print("Then much to your embarrassment you accidentally call the computer 'mom'. Both of you go into awkward silence.")
            print(" ")
        else:
            print("While trying to decide what to say to your concerned computer your GPS bleeps. You are closing in on your destination.")

    elif buckle.lower() == 'yes':
        buckle = True
        print(" ")
        print(f"The computer seems pleased. 'Good to be safe, Captain {last_name}'")
        import time
        time.sleep(2)
        print("...")
        print("Now you can only see a starry black through your windows. There is a low warping noise from the engines as the ship prepares to make the jump to the fueling station.")
        print("The tiny stars become smudged lines as the ship leaps forward with a loud warble. Being buckled, you have no trouble holding yourself against the jump.")
        print(" ")
        
    print("Eventually the ship slows down, and you see the fueling station appear before you. It's a very bright building sitting stoutly upon a very large, breathable astroid.")
    print("The ship lands, docking next to a automatic-fuel-pump. You get a good look at the station's main building. It looks pretty old, but sturdy. It reminds you of some ancient photos of Earth 'gas' stations.")
    print("You also notice that there are lots of other ships here. The main building looks packed.")
    print("...")
    import time
    time.sleep(6)
    print("'Captain,' the ship chimes, 'Why don't you go get yourself a snack for the rest of the ride. I can handle fueling the ship.'")
    snack = input("Go inside and buy a snack? YES/NO: ")
    while snack.lower() != 'yes' and snack.lower() != 'no':
        print(" ")
        print("Its a simple yes or no question. You want a snack or not?")
        snack = input("YES/NO: ")
    if snack.lower() == 'yes':
        print(" ")
        print("Smiling, you nod at the computer, already deciding which of your favorite snacks you are going to look for first. You walk out of your navagation room, pass through the rest of the ship, and out the bay doors..")
        print(" ")
        print("As you walk out of your ship you take time to admire how clean the artifical air is on this astroid. Normally fuel stations weren't very well kept in that regard. Your shoes leave marks on the grey dust under you. Though, the ground is so worn that your own shoeprint is hardly noticable among the dozens of others.")
        print("You push open the main building's doors and find yourself surprised. The inside was nothing like the worn down outside. A very bright, but beautiful room opens up to you. The walls were very well decorated with art, the counter and shelves were clean, and even if the place was full of people of all shapes sizes and origins, it still felt very open and welcoming. With the clean air and fantastic accomodations, it's no wonder the place is packed. If you had known about this station before you would've come here more often too.")
        print("...")
            
        done = input("Are you finished admiring the place? YES/NO: ")
        if done.lower() == 'yes':
            print(" ")
        else:
            not_done_1 = input("You keep admiring the place. Are you finished now? YES/NO: ")
            if not_done_1.lower() == 'yes':
                print(" ")
            else:
                not_done_2 = input("People are giving you weird looks. Are you finished now? YES/NO: ")
                if not_done_2.lower() == 'yes':
                    print(" ")
                else:
                    not_done_3 = input("Please be done. Some tough looking aliens in the corner are really uncomfortable by your infinitely blank stare. Are you finished now? YES/NO: ")
                    if not_done_3.lower() == 'yes':
                        print(" ")
                    else:
                        not_done_4 = input("You've stood so long in the doorway staring with that goofus smile plastered on your face that the tough aliens in the corner have stood up. Are you finished now? YES/NO: ")
                        if not_done_4.lower() == 'yes':
                            print(" ")
                        else:
                            print(" ")
                            print("The tough aliens in the corner nod at the cashier (who also looks very perturbed by your decisions) and they walk up to you.")
                            print("'Hey punk. You gonna buy something or what?' They say to you, folding their (many) arms.")
                            oh_no = input("How do you answer? POLITE/HONEST/TOUGH/STARE: ")

                            if oh_no.lower() == 'polite':
                                print("...")
                                print("You look at the aliens and say you are sorry. You remove yourself from the doorway to buy your snack. They let you pass and get on with your business.")
                            elif oh_no.lower() == 'honest':
                                print("...")
                                print("You look at the aliens and tell them you were just so amazed by this beautiful station that you lost track of things. They nod approvingly.")
                                print("One of them looks particularly happy and raises all four of his arms for you to highfive.")
                                print("After you highfive^4 him, he says 'This is my brother's place, lots of work goes into cleaning and keeping the peace.'")
                                print("Then he gives you five zorp dollars and tells you to buy whatever you like with it.")
                            elif oh_no.lower() == 'tough':
                                print("...")
                                print("You puff out your chest and use a growly voice. 'That's none of your business... punk!'")
                                spit = input("Spit in the leader's face? YES/NO: ")
                                if spit.lower() == 'yes':
                                    print(" ")
                                    print("After spitting in the leader alien's face he immediately punches you with all four of his arms. You are knocked out cold.")
                                    print("Better space travel next time.")
                                    input('Press enter to exit: ')
                                    exit()
                                elif spit.lower() == 'no':
                                    print(" ")
                                    print("You give the leader the stink eye. While doing so you say you are gonna buy a snack and then leave. The aliens begrugingly let you pass while you stare down the leader.")
                                else:
                                    print(" ")
                                    print("While trying to decide whether or not to spit, you hock ever so slightly, and the leader guesses your intentions. He punches you in the face with all four of his arms. You are knocked out cold.")
                                    print("Better space travel next time.")
                                    input('Press enter to exit: ')
                                    exit()
                            elif oh_no.lower() == 'stare':
                                print("...")
                                print("You don't say anything and simply keep staring. The aliens look at each other, concerned.")
                                print("'Uh, buddy. You ok?' The leader asks you.")
                                empty_head = input("Are you ok? YES/NO:")
                                if empty_head.lower() == 'yes':
                                    print(" ")
                                    print("You finally snap out of your trance. You nod, tell them you are fine, and then go to buy your snacks. The aliens don't stop you, but they certainly look perplexed.")
                                if empty_head.lower() == 'no':
                                    print(" ")
                                    print("You just keep staring at them and don't stop. The aliens all agree to get you some help. Eventually you are called a space-ambulance and are sent to the nearest healing-station.")
                                    print("The nurses all diagnose you with 'amazement sickness' (a disease where someone is just so flabergassed that all their functions stop) and all laugh at you for having caught it at a gas station.")
                                    print("Better space travel next time.")
                                    input('Press enter to exit: ')
                                    exit()
                            elif oh_no.lower() != 'polite' and oh_no.lower() != 'honest' and oh_no.lower() != 'tough' and oh_no.lower() != 'stare':
                                print("...")
                                print("While trying to decide on what to do, you don't say anything and simply keep staring. The aliens look at each other, concerned.")
                                print("'Uh, buddy. You ok?' The leader asks you.")
                                empty_head = input("Are you ok? YES/NO:")
                                if empty_head.lower() == 'yes':
                                    print(" ")
                                    print("You finally snap out of your trance. You nod, tell them you are fine, and go to buy your snacks. The aliens don't stop you, but they certainly look perplexed.")
                                if empty_head.lower() == 'no':
                                    print(" ")
                                    print("You just keep staring at them and don't stop. The aliens all agree to get you some help. Eventually you are called a space-ambulance and are sent to the nearest healing-station.")
                                    print("The nurses all diagnose you with 'amazement sickness' (a disease where someone is just so flabergassed that all their functions stop) and all laugh at you for having caught it at a gas station.")
                                    print("Better space travel next time.")
                                    input('Press enter to exit: ')
                                    exit()
                
        print(" ")
        print(f"You go to search for your snack and quickly find your favorite. 'Ah, {yum}', you smile, grabbing a big bag of them. Carrying your prize, you go up to the cashier. You put your money on the table and they check out the bag of {yum}.")
        print(f"The cashier looks at you and then out the window. 'Is that {color} ship yours?' she asks.")
        my_ship = input("Do you tell her it's your ship? YES/NO: ")
        if my_ship.lower() == 'yes':
            print(" ")
            print("She grunts and says nothing else.")
        elif my_ship.lower() == 'no':
            print(" ")
            print("She grunts and then says 'Good. I hate that color.'... She says nothing else. You have no idea why she brought that up and you feel slightly offended.")
        else:
            print(" ")
            print("She grunts and mumbles something about awful colors and hippies. You arent entirely sure what she means, but you get the sense that she doesn't like how your ship looks.")
                
        print("You finish your purchase and begin to leave. Taking one last look at the pretty station, you exit and return to your ship.")
        print("Unlocking the doors, you step inside and are cheerilly greeted by the computer.")
        print("...")
        import time
        time.sleep(4)
        print(f"'Welcome back, Captain {last_name}. Let me guess, you've gotten that {yum} snack? Either way, I have finished refueling.'")

    elif snack.lower() == 'no':
        print(" ")
        print("You decide you don't really have time or energy to go get a snack. The goal was to get fuel and leave. The computer seems content with your decision, and lets you take a minute to relax while it finishes re-fueling.")
        import time
        time.sleep(3)
        print("A few mintues go by until the ship chimes at you,")
        print("...")
        print(f"'Refueling is complete, Captain {last_name}.'")

    print(" ")
    print("You restart the navagation system, ready to travel again.")
    ready_gas_go = input("Ready to go? YES/NO: ")
    if ready_gas_go.lower() == 'yes':
        print("With your spaceship in gear and fuel in the tank you put your hands on the wheel. But suddenly the computer stops you.")
    elif ready_gas_go.lower() == 'no':
        print("You want to check everything again before taking off. Something just feels... off. The answer as to what is quickly answered when the computer blurts out at you.")
    import time
    time.sleep(2)
    print("'WAIT. Captain, my radars are picking something up...'")
    import time
    time.sleep(2)
    print("'There's a Klezian ship circling the astroid we're on.' says the computer.")
    print(" ")
    print(f"You shutter. Klezians are an awful breed of alien that look like giant {evil_alien}s. Worse, they are aggressively territorial.")
    circling_blorf = input("'What should we do, Captain?' asks the computer. FIGHT/RUN/STAY/PANIC: ")
    while circling_blorf.lower() != 'fight' and circling_blorf.lower() != 'run' and circling_blorf.lower() != 'stay' and circling_blorf.lower() != 'panic':
        print(" ")
        print("You stand there perplexed by the situation, trying to decide what to do. The ships computer prompts you again.")
        circling_blorf = input("'What should we do, Captain?' asks the computer. FIGHT/RUN/STAY/PANIC: ")
    if circling_blorf.lower() == 'fight':
        print(" ")
        print(f"You decide to show these {evil_alien}ish Klezians who's in charge of this galaxy sector... Gearing your ship you ready the blasters, charging them up. Adrenaline rushes through you as you buckle in again.")
        print("'Blasters are ready.' Chimes the computer.")
        print("You grab the manual wheel and blast off the asteroid, heading straight for the Klezian ship.")
        import time
        time.sleep(2)
        print("'Wait Captain... stop the ship.' calls the computer, sounding nervous.")
        stop_ship_1 = input("Do you stop the ship? YES/NO: ")
        while stop_ship_1.lower() != 'yes' and stop_ship_1.lower() != 'no':
            print(" ")
            print("Now is not the time to be stubborn. It's a yes or no question that may have your life on the line.")
            stop_ship_1 = input("Do you stop the ship? YES/NO: ")
        if stop_ship_1.lower() == 'yes':
            print(" ")
        elif stop_ship_1.lower() == 'no':
            print(" ")
            print("You don't stop and your ship continues to blast straight toward the Klezian ship.")
            import time
            time.sleep(2)
            print(f"'Captain {last_name}, I insist you stop the ship!' presses the computer. Its tone sounds even more tense.")
            stop_ship_2 = input("Do you stop the ship? YES/NO: ")
            while stop_ship_2.lower() != 'yes' and stop_ship_2.lower() != 'no':
                print(" ")
                print("Please enter a yes or a no. You are about to go into battle, you don't have time to be incongruous.")
                stop_ship_2 = input("Do you stop the ship? YES/NO: ")
            if stop_ship_2.lower() == 'yes':
                print(" ")
            elif stop_ship_2.lower() == 'no':
                print(" ")
                print("'CAPTAIN. MY RADAR HAS NEW INFO! THERE'S MORE THAN ONE SHIP YOU'LL GET BLASTED INTO A THOUSAND PIEC-' shouts the computer before a dozen Klezian ships surround you.")
                print("Before you can react they set their blasters on you and in a flash of bright green lazers, you and your ship are blown to oblivion.")
                print("...")
                print("Better space travel next time.")
                input('Press enter to exit: ')
                exit()
        print("You stop the ship.")
        import time
        time.sleep(2)
        print("'My radar has new info, there's more than one ship now. Many more.' informs the computer. 'There's no way we would be successful in fighting them. You have some time to decide what else to do before they notice you, Captain.'")
        fight_maybe = input("What do you do? RUN/FIGHT: ")
        while fight_maybe.lower() != 'run' and fight_maybe.lower() != 'fight':
            print(" ")
            print("While deciding what to do, you take too long and the Klezians find you.")
            print("Before you can react they set their blasters on you and in a flash of bright green lazers, you and your ship are blown to oblivion.")
            print("...")
            print("Better space travel next time.")
            input('Press enter to exit: ')
            exit()
        if fight_maybe.lower() == 'run':
            print(" ")
            print(f"You decide it's time to disengage and let those {evil_alien}ish bullies do whatever they plan to do to the asteroid. Maybe you can call for help from the Galactic Police Force once you are out of range.")
            print(" ")
        if fight_maybe.lower() == 'fight':
            print(" ")
            print(f"You decide to fight anyway. You fly in, soaring in your bright {color} ship, guns at the ready.")
            print("Before you can react they set their own blasters on you and in a flash of bright green lazers, you and your spaceship are blown to oblivion.")
            print("...")
            print("Better space travel next time.")
            input('Press enter to exit: ')
            exit()
    if circling_blorf.lower() == 'run':
        print(" ")
        print("You decide that you aren't equiped to take on a Klezian ship. You keep the coordinates set to Seeplos 98, and prepare to take evasive action.")
        print("The ship takes notice of your decision,'I agree, it would be best to leave. We can contact the Galactic Police Force once in the clear.'")
        print(" ")
    if circling_blorf.lower() == 'stay':
        print(" ")
        print("You decide to just sit tight... The computer on the other hand doesn't seem to be as happy to wait around.")
        print("'Captain. Klezians are well known to cause destruction wherever they go.' informs the computer, 'I suggest we leave.'")
        stay_or_naw = input("Do you take the computers advice? YES/NO: ")
        while stay_or_naw.lower() != 'yes' and stay_or_naw.lower() != 'no':
            print(" ")
            print("Your poor computer is waiting for a yes or a no. You should answer properly.")
            stay_or_naw = input("Do you take the computers advice? YES/NO: ")
        if stay_or_naw == 'yes':
            print(" ")
            print("You decide that you aren't equiped to take on a Klezian ship. You keep the coordinates set to Seeplos 98, and prepare to take evasive action.")
            print("The ship takes notice of your decision,'Thank you, Captain. I am in no mood to be destroyed today. We can contact the Galactic Police Force once in the clear.'")
            print(" ")
        elif stay_or_naw == 'no':
            print(" ")
            print("You ignore your ship's warnings. Surely this will blow over.")
            print("...")
            import time
            time.sleep(2)
            print("You watch as the radar suddenly goes from showing one Klezian ship to dozens.")
            print("Before you can react they surround the fueling station, setting their blasters on all the idle spaceships in the lot. In a flash of bright green lazer blasts you and your spaceship are blown to oblivion.")
            print("...")
            print("Better space travel next time.")
            input('Press enter to exit: ')
            exit()
    if circling_blorf.lower() == 'panic':
        print(" ")
        print("Klezians are well known for leaving destruction in their wake. You know this all too well and begin to freak out. A one person panic party ensues and you hop/dance around the navagation room in a freakish frenzy.")
        print(" ")
        print(f"'{first_name}! Calm down, now is not the time to panic.' Insists the computer. 'My statistics indicate that we should flee from this fueling station.'")
        stay_or_naw_2 = input("Do you take the computers advice? YES/NO: ")
        while stay_or_naw_2.lower() != 'yes' and stay_or_naw_2.lower() != 'no':
            print(" ")
            print("Your poor computer is waiting for a yes or a no. You should answer properly.")
            stay_or_naw_2 = input("Do you take the computers advice? YES/NO: ")
        if stay_or_naw_2 == 'yes':
            print(" ")
            print("You calm down and decide that you aren't equiped to take on a Klezian ship. You keep the coordinates set to Seeplos 98, and prepare to take evasive action.")
            print("The ship takes notice of your decision,'Thank you, Captain. I am in no mood to be destroyed today. We can contact the Galactic Police Force once in the clear.'")
            print(" ")
        elif stay_or_naw_2 == 'no':
            print(" ")
            print("You ignore your ship's warnings and continue your panic party.")
            import time
            time.sleep(2)
            print(" ")
            print("In your frenzy, you catch a small glimpse of the radar as it suddenly goes from showing one Klezian ship to dozens...")
            print("Before you can go into a mega-panic they surround the fueling station, setting their blasters on all the idle spaceships in the lot. In a flash of bright green lazer blasts you and your spaceship are blown to oblivion.")
            print("...")
            print("Better space travel next time.")
            input('Press enter to exit: ')
            exit()
            
    print("You prepare yourself for take-off. As you are blasting away from the fueling station, the Klezian ship you detected from the fueling station spots you.")
    print(f"Those {evil_alien}ish creatures take aim as you begin the jump to hyperspeed.")
    import time
    time.sleep(2)
    print("There's a flash of green lazers...")
    import time
    time.sleep(2)
    print("...")
    print("Your spaceship takes a massive hit, and jolts forward.")

    if buckle == True:
        print("Its very lucky that you had your seatbelt on. Dispite losing all the air in your lungs for a moment, you survive the violent jolt.")
        print("You and your ship make the jump and make it out of there. Damaged, but safe.")
        print("...")
        print(f"'Good work Captain {last_name}.' commemorates the computer with a sigh of relief. 'We'll make it to planet Seeplos 98 in good time.'")
        print("You decide to let the autopilot do its thing while you sit back in your chair, relieved.")
        print("The rest of your trip is smooth sailing. The Galactic Police Force is called once you get to a good reception area, and you land safely on Seeplos 98.")
        print("Great game.")
        print(" ")
        input('Press enter to exit: ')
        exit()

    if buckle == False:
        print("Once again you have refained from buckling in, having already decided that you had no need. You are violently jerked forward by the hit, and you mangage to crack the front window with your face.")
        print("Air escapes the spaceship as blood escapes from your head.")
        import time
        time.sleep(2)
        print("...")
        print(f"'Captain {last_name}!... {first_name}!' You hear your ship call out as the jump to hyperspace begins. You flitter out of consciousness.")
        print("Lucklily your ship is able to navagate to Seeplos 98 without your direction. Once it has landed, the computer summons medics and authorities in the area to your aid.")
        print("You get the help you need, and survive the head trama. But are scarred in the face from the incident for the rest of your life.")
        print("Good game.")
        print(" ")
        input('Press enter to exit: ')
        exit()





#NOT GAS STATION!!!!!!!





elif maybe_gas.lower() == 'no':
    print("The desk hums again as the main screen shows a map. The GPS (Galaxy Positioning System) shows a straight line from your current position to Seeplos 98.")
    import time
    time.sleep(2)
    print("The metal under your chair begins to vibrate, and you feel a jolt as the weight of the ship begins to leave the ground. In a flash clouds flying past, and g-force pulling hard on your body, you leave the atmosphere.")
    print("A chiding tone emulates in the computer's voice as it says,'...Please buckle in. You never know what can happen while traveling in hyperspace.'")
    
    buckle = input("Buckle in? (YES/NO): ")
    while buckle.lower() != 'yes' and buckle.lower() != 'no':
        print("That wasen't a yes or no. Do you buckle in or not?")
        buckle = input("Buckle in? (YES/NO): ")

    if buckle.lower() == 'yes':
        buckle == True
        print(f"The computer seems pleased. 'Good to be safe, Captain {last_name}'")
        import time
        time.sleep(2)
        print(" ")
        print("Now you can only see a starry black through your windows. There is a low warping noise from the engines as the ship prepares to make the jump to Seeplos 98.")
        print("The tiny stars become smudged lines as the ship leaps forward with a loud warble. Being buckled, you have no trouble holding yourself against the jump.")

    elif buckle.lower() == 'no':
        buckle == False
        print(f"The computer huffs. 'I suppose you are the Captain. Do as you will, {first_name}.'")
        import time
        time.sleep(2)
        print("...")
        print("Now you can only see a starry black through your windows. There is a low warping noise from the engines as the ship prepares to make the jump to Seeplos 98.")
        print("The tiny stars become smudged lines as the ship leaps forward with a loud warble.")
        print("Having not buckled, you sway in your seat as the ship makes the jump. Your years of experience in space keeps you in your seat, however, and you let out a shout of thrilled excitment as you feel the g-force throw you around.")
        print(f"The ships voice turns sour at your hoots. 'Someday, you'll regret not buckling in, Captain {last_name}... My data indicates that the most space accidents happen when the recipients aren't buckled.'")
        rude_boi = input("How do you respond? RUDE/IGNORE/KIND/OTHER: ")
        if rude_boi.lower() == 'rude':
            print(" ")
            ("You rebuke the computer for telling you what to do (and for it's sour tone). After all, your spaceship, your decision. ")
            (f"'Sorry, Captain {last_name}.' the computer apologises.")
        elif rude_boi.lower() == 'ignore':
            print(" ")
            print("You ignore the overly worried computer and continue enjoying the ride.")
        elif rude_boi.lower() == 'kind':
            print(" ")
            print("You thank the computer for its concerns, but you insist that you are capable of handling yourself.")
            print(f"'Alright Captain {last_name}. I trust your judgement.' says the computer.")
        elif rude_boi.lower() == 'other':
            print(" ")
            print("While discussing the merits of NOT wearing a seatbelt the computer brings up that all too worn out argument; the one where 'if all your friends were to jump off the main bridge of a ship, would you follow'. You tell the computer that since you are the Captain you literally OWN the main bridge of the ship.")
            print("Then much to your embarrassment you accidentally call the computer 'mom'. Both of you go into awkward silence.")
        else:
            print(" ")
            print("While discussing the merits of NOT wearing a seatbelt the computer brings up that all too worn out argument; the one where 'if all your friends were to jump off the main bridge of a ship, would you follow'. You tell the computer that since you are the Captain you literally OWN the main bridge of the ship.")
            print("Then much to your embarrassment you accidentally call the computer 'mom'. Both of you go into awkward silence.")


#MOVING ON

    print("...")
    print("You've seen it a hundred times over. Yet, hyperspace is allways facinating to look at. Infinite darkness is pierced by streaking lights- each being a single star. Each star more massive than any planet you've ever tread upon, appearing only as brief flashes of miniscule light.")
    space_done = input("Are you finished admiring hyperspace? YES/NO: ")
    if space_done.lower() == 'yes':
        print("...")
    else:
        space_not_done_1 = input("You keep admiring hyperspace and it's unique visuals. Are you finished now? YES/NO: ")
        if space_not_done_1.lower() == 'yes':
            print("...")
        else:
            space_not_done_2 = input("Out of the corner of your eye, you see a bleeping red light appear on the controls in front of you. You should probably look at that. Are you finished now? YES/NO: ")
            if space_not_done_2.lower() == 'yes':
                print("...")
            else:
                space_not_done_3 = input("Now the GPS monitor has fizzed out- showing only a black screen- and the red light continues to flash. Are you finished now? YES/NO: ")
                if space_not_done_3.lower() == 'yes':
                    print("...")
                else:
                    space_not_done_4 = input(f"You've sat so long staring with that goofus smile plastered on your face, ignoring your spaceships cries for attention. Your computer pipes up, 'Captain {last_name}? Something's come up.' Are you finished now? YES/NO: ")
                    if space_not_done_4.lower() == 'yes':
                        print("...")
                    else:
                        print(" ")
                        print("Your computer finally grabs your attention. 'CAPTAIN.' it shouts anxiously.")
                        print(" ")
    print("Once you've finally looked away from the eerie beauty of outerspace, you notice that warning signs are going off on the controls in front of you. More frighteningly your GPS has gone dark, and you can't turn it back on.")
    print("Something is very wrong.")
    print("The view outside is begining to change. The stars, once zooming past, are now slowing down and becoming motionless lights once more. You've come out of hyperspace. But, Seeplos 98 is nowhere in sight.")
    print("Knowing that you were nearly out of fuel earlier, you check the tank gauge. Though, strangely, there's still enough for the ship to move forward. So unless the gauge is malfunctioning, something else is going on.")
    print(" ")
    first_response = input("What do you do first? Restart the GPS, ask the computer what's going on, check the fuel gauge, or try to see if there's been a malfunction in the engine? GPS/COMPUTER/FUEL/ENGINE/OTHER: ")
    if first_response.lower() == 'gps':
        print(" ")
        print("With some tinkering you manage to restart the GPS system. It's very fuzzy, as if it's been tampered with. You can barely make out where your ship is, and it's nowhere near your destination. You seem to be stranded in mid-space.")
        second_response = input("What do you want to check next? COMPUTER/FUEL/ENGINE/OTHER: ")
        if second_response.lower() == 'computer':
            print("You ask the computer for an assesment.")
            print("'I'm sorry, Captain. My systems are all funtioning fine. Though, I can't connect to any other planets, bases, or ships around. There's something blocking the signals.")
        elif second_response.lower() == 'fuel':
            print("You get up from your seat, exit the navagation room, and walk to the fuel tank. On the wall there's a handy see-through indicator to measure how much fuel is left. Looking at it, you find that there is exactly as much fuel as the gauge said, so fuel amount isn't the problem.")
            print("Puzzled, you return to the navagation room.")
        elif second_response.lower() == 'engine':
            print("You get up from your seat and check on the engine room. Amist the wires, tubes, and glowing carbon coils, you see nothing wrong.")
            print("Once certain that the engines were not to blame for the stange stop, you return to the navagation room.")
        elif second_response.lower() == 'other':
            print(f"Not knowing how to react, you respond to random muscle memory. You toy with the desk in front of you and open the drawer under your controls. Inside you find an old, half-empty bag of {yum}.")
            eat_it = input(f"Do you eat what's left? YES/NO: ")
            while eat_it.lower() != 'yes' and eat_it.lower() != 'no':
                print("That wasen't a yes or no. These are important life choices you need to make. Please answer correctly.")
                eat_it = input(f"Do you eat what's left? YES/NO: ")
            if eat_it.lower() == 'yes':
                eat_it = True
                print(" ")
                print(f"Amidst potential spaceship system failure, you eat a questionable bag of stale {yum}. The amount of time it's been in that drawer is unknown. You wolf it down, and begin to feel a tad odd in the stomach. Nevertheless, you tell yourself it was totally worth it.")
            elif eat_it.lower() == 'no':
                print(" ")
                print("Although you are tempted, you throw the bag in the trash. Best not to risk it.")
        else:
            print("It seems you've either misspelled your answer or picked something other than your options. Either way, you've goofed around on your ship long enough that the next event is going to happen, whether you like it or not.")

    elif first_response.lower() == 'computer':
        print(" ")
        print("You ask the computer for an assesment.")
        print("'I'm sorry, Captain. My systems are all funtioning fine. Though, I can't connect to any other planets, bases, or ships around. There's something blocking the signals.")
        second_response = input("What do you want to check next? GPS/FUEL/ENGINE/OTHER: ")
        if second_response.lower() == 'gps':
            print("With some tinkering you manage to restart the GPS system. It's very fuzzy, as if it's been tampered with. You can barely make out where your ship is, and it's nowhere near your destination. You seem to be stranded in mid-space.")
        elif second_response.lower() == 'fuel':
            print("You get up from your seat, exit the navagation room, and walk to the fuel tank. On the wall there's a handy see-through indicator to measure how much fuel is left. Looking at it, you find that there is exactly as much fuel as the gauge said, so fuel amount isn't the problem.")
            print("Puzzled, you return to the navagation room.")
        elif second_response.lower() == 'engine':
            print("You get up from your seat and check on the engine room. Amist the wires, tubes, and glowing carbon coils, you see nothing wrong.")
            print("Once certain that the engines were not to blame for the stange stop, you return to the navagation room.")
        elif second_response.lower() == 'other':
            print(f"Not knowing how to react, you respond to random muscle memory. You toy with the desk in front of you and open the drawer under your controls. Inside you find an old, half-empty bag of {yum}.")
            eat_it = input(f"Do you eat what's left? YES/NO: ")
            while eat_it.lower() != 'yes' and eat_it.lower() != 'no':
                print("That wasen't a yes or no. These are important life choices you need to make. Please answer correctly.")
                eat_it = input(f"Do you eat what's left? YES/NO: ")
            if eat_it.lower() == 'yes':
                eat_it = True
                print(" ")
                print(f"Amidst potential spaceship system failure, you eat a questionable bag of stale {yum}. The amount of time it's been in that drawer is unknown. You wolf it down, and begin to feel a tad odd in the stomach. Nevertheless, you tell yourself it was totally worth it.")
            elif eat_it.lower() == 'no':
                print(" ")
                print("Although you are tempted, you throw the bag in the trash. Best not to risk it.")
        else:
            print("It seems you've either misspelled your answer or picked something other than your options. Either way, you've goofed around on your ship long enough that the next event is going to happen, whether you like it or not.")
    
    elif first_response.lower() == 'fuel':
        print(" ")
        print("You get up from your seat, exit the navagation room, and walk to the fuel tank. On the wall there's a handy see-through indicator to measure how much fuel is left. Looking at it, you find that there is exactly as much fuel as the gauge said, so fuel amount isn't the problem.")
        print("Puzzled, you return to the navagation room.")
        second_response = input("What do you want to check next? GPS/COMPUTER/ENGINE/OTHER: ")
        if second_response.lower() == 'gps':
            print("With some tinkering you manage to restart the GPS system. It's very fuzzy, as if it's been tampered with. You can barely make out where your ship is, and it's nowhere near your destination. You seem to be stranded in mid-space.")
        elif second_response.lower() == 'computer':
            print("You ask the computer for an assesment.")
            print("'I'm sorry, Captain. My systems are all funtioning fine. Though, I can't connect to any other planets, bases, or ships around. There's something blocking the signals.")
        elif second_response.lower() == 'engine':
            print("You get up from your seat and check on the engine room. Amist the wires, tubes, and glowing carbon coils, you see nothing wrong.")
            print("Once certain that the engines were not to blame for the stange stop, you return to the navagation room.")
        elif second_response.lower() == 'other':
            print(f"Not knowing how to react, you respond to random muscle memory. You toy with the desk in front of you and open the drawer under your controls. Inside you find an old, half-empty bag of {yum}.")
            eat_it = input(f"Do you eat what's left? YES/NO: ")
            while eat_it.lower() != 'yes' and eat_it.lower() != 'no':
                print("That wasen't a yes or no. These are important life choices you need to make. Please answer correctly.")
                eat_it = input(f"Do you eat what's left? YES/NO: ")
            if eat_it.lower() == 'yes':
                eat_it = True
                print(" ")
                print(f"Amidst potential spaceship system failure, you eat a questionable bag of stale {yum}. The amount of time it's been in that drawer is unknown. You wolf it down, and begin to feel a tad odd in the stomach. Nevertheless, you tell yourself it was totally worth it.")
            elif eat_it.lower() == 'no':
                print(" ")
                print("Although you are tempted, you throw the bag in the trash. Best not to risk it.")
        else:
            print("It seems you've either misspelled your answer or picked something other than your options. Either way, you've goofed around on your ship long enough that the next event is going to happen, whether you like it or not.")

    elif first_response.lower() == 'engine':
        print(" ")
        print("You get up from your seat and check on the engine room. Amist the wires, tubes, and glowing carbon coils, you see nothing wrong.")
        print("Once certain that the engines were not to blame for the stange stop, you return to the navagation room.")
        second_response = input("What do you want to check next? GPS/COMPUTER/FUEL/OTHER: ")
        if second_response.lower() == 'gps':
            print("With some tinkering you manage to restart the GPS system. It's very fuzzy, as if it's been tampered with. You can barely make out where your ship is, and it's nowhere near your destination. You seem to be stranded in mid-space.")
        elif second_response.lower() == 'computer':
            print("You ask the computer for an assesment.")
            print("'I'm sorry, Captain. My systems are all funtioning fine. Though, I can't connect to any other planets, bases, or ships around. There's something blocking the signals.")
        elif second_response.lower() == 'fuel':
            print("You get up from your seat, exit the navagation room, and walk to the fuel tank. On the wall there's a handy see-through indicator to measure how much fuel is left. Looking at it, you find that there is exactly as much fuel as the gauge said, so fuel amount isn't the problem.")
            print("Puzzled, you return to the navagation room.")
        elif second_response.lower() == 'other':
            print(f"Not knowing how to react, you respond to random muscle memory. You toy with the desk in front of you and open the drawer under your controls. Inside you find an old, half-empty bag of {yum}.")
            eat_it = input(f"Do you eat what's left? YES/NO: ")
            while eat_it.lower() != 'yes' and eat_it.lower() != 'no':
                print("That wasen't a yes or no. These are important life choices you need to make. Please answer correctly.")
                eat_it = input(f"Do you eat what's left? YES/NO: ")
            if eat_it.lower() == 'yes':
                eat_it = True
                print(" ")
                print(f"Amidst potential spaceship system failure, you eat a questionable bag of stale {yum}. The amount of time it's been in that drawer is unknown. You wolf it down, and begin to feel a tad odd in the stomach. Nevertheless, you tell yourself it was totally worth it.")
            elif eat_it.lower() == 'no':
                print(" ")
                print("Although you are tempted, you throw the bag in the trash. Best not to risk it.")
        else:
            print("It seems you've either misspelled your answer or picked something other than your options. Either way, you've goofed around on your ship long enough that the next event is going to happen, whether you like it or not.")

    elif first_response.lower() == 'other':
        print(f"Not knowing how to react, you respond to random muscle memory. You toy with the desk in front of you and open the drawer under your controls. Inside you find an old, half-empty bag of {yum}.")
        eat_it = input(f"Do you eat what's left? YES/NO: ")
        while eat_it.lower() != 'yes' and eat_it.lower() != 'no':
            print("That wasen't a yes or no. These are important life choices you need to make. Please answer correctly.")
            eat_it = input(f"Do you eat what's left? YES/NO: ")
        if eat_it.lower() == 'yes':
            eat_it = True
            print(" ")
            print(f"Amidst potential spaceship system failure, you eat a questionable bag of stale {yum}. The amount of time it's been in that drawer is unknown. You wolf it down, and begin to feel a tad odd in the stomach. Nevertheless, you tell yourself it was totally worth it.")
        elif eat_it.lower() == 'no':
            print(" ")
            print("Although you are tempted, you throw the bag in the trash. Best not to risk it.")
    
    else:
        print("It seems you've either misspelled your answer or picked something other than your options. Either way, you've goofed around on your ship long enough that the next event is going to happen, whether you like it or not.")

#THEY ARE COMING!!!! DUN DUN DUN    
    print("...")
    print("While checking your spaceship, you hear a loud warble from outside. Your entire vessle jolts a little, and you barely catch yourself from falling to the floor.")
    print("That didn't come from your ship.")
    print(f"'Captain {last_name}. I've detected another spaceship under a cloaking device' Informs your computer. 'They seem to have stopped our systems... perhaps they are the ones who pulled us out of hyperspace.'")
    first_contact = input("What do you do? INSPECT/PANIC/FIGHT/OTHER: ")
    while first_contact.lower() != 'inspect' and first_contact.lower() != 'panic' and first_contact.lower() != 'fight' and first_contact.lower() != 'other':
        print("Please pick on of the options.")
        first_contact = input("What do you do? INSPECT/PANIC/FIGHT/OTHER: ")
    if first_contact.lower() == 'inspect':
        print(" ")
        print("Now is not the time to panic or jump to conclusions. You ask the computer for an analysis on the lifeforms while you search for the hidden ship.")
        print("'I detect only a few lifeforms...' says the computer, 'I'll run the DNA readings.'")
        import time
        time.sleep(2)
        print(f"Only a few moments pass, however, before the mysterious spaceship comes out of hiding. Out of the solar-windshield you see a very frightening sight. The spaceship before you is Klezian. Belonging to an aggressive alien race that look like giant {evil_alien}s.")
        print("You nearly fall into panic, knowing full well that the Klezians will kill at any wrong move. But the computer thinks out loud, stopping your own thoughts.")
        print("'Captain... my readings don't make sense. The Klezian ship doesn't match my data banks.'")

    elif first_contact.lower() == 'panic':
        print(" ")
        print("You fall into a frenzy. A one person panic-party ensues in the navagation room.")
        print(f"'Calm down, {first_name}.' scolds the computer amist the wails and frantic galavanting. 'Let me see if I can figure out who it is before jumping to concusions.'")
        print("'I detect only a few lifeforms...' says the computer, still trying to talk over your shrieks, 'I'll run the DNA readings.'")
        stop_panic = input("Do you stop panicing and listen? YES/NO: ")
        while stop_panic.lower() != 'yes' and stop_panic.lower() != 'no':
            print("Please pick one of the options.")
            stop_panic = input("Do you stop panicing and listen? YES/NO: ")
        if stop_panic.lower() == 'yes':
            print(" ")
            print("You calm down. The computer is right. A good few seconds pass while you take deep breaths.")
            print(f"Eventually the mysterious spaceship comes out of hiding, and out of the solar-windshield you see a very frightening sight. The spaceship before you is Klezian. Belonging to an aggressive alien race that look like giant {evil_alien}s.")
            print("You nearly fall into panic again, knowing full well that the Klezians will kill at any wrong move. But the computer thinks out loud, stopping your own thoughts.")
            print("'Captain... my readings don't make sense. The Klezian ship doesn't match my data banks.'")
        elif stop_panic.lower() == 'no':
            print(" ")
            print("You are just so consternated in hysteria that your own hair is being torn out and thrown about the ship. The computer tries to talk over you but its robotic voice simply cannot outdo your wittless wails.")
            print(f"Eventually the mysterious spaceship comes out of hiding, and out of the solar-windshield you see a very frightening sight. The spaceship before you is Klezian. Belonging to an aggressive alien race that look like giant {evil_alien}s.")
            print("This of course freaks you out even more. You know full well that the Klezians will kill at any wrong move. Dispite the computer begging you to calm down, your panic is very hard to control.")
            stop_panic_2 = input("Do you try to stop panicing? YES/NO: ")
            while stop_panic_2.lower() != 'yes' and stop_panic_2.lower() != 'no':
                print("Please pick one of the options.")
                stop_panic_2 = input("Do you try to stop panicing? YES/NO: ")
            if stop_panic_2.lower() == 'yes':
                print("You calm down. A few seconds pass while you take deep breaths.")
                print("'Thank goodness you've stopped shrieking!' the computer huffs angrily, 'We need to be delicate!... As I was saying, there's something very strange going on with their ship. My readings don't make sense- it doesn't match my data banks.'")
            if stop_panic_2.lower() == 'no':
                print(" ")
                print("Never before in the history of the entire galaxy has anyone lost their crap as much as you do now. Some kind of furious leaping-rhumba with jazzhands erupts out of you.")
                print("You vision is obscured by your own frenzy that you don't even comprehend the fact that you brushed past the self-destruct button.")
                print(f"'{first_name}! Be careful you almost hit the-'")
                print(f"But before the computer finishes you shmACK it with a jazzy hand. Your beautiful {color} colored spaceship immediately explodes with the burning rage of a dying star- taking the Klezian ship with it.")
                print("Who knew self-destruct buttons would be so dangerous.")
                print(" ")
                input('Press enter to exit: ')
                exit()

    elif first_contact.lower() == 'fight':
        print(" ")
        print("You may not be able to see them now, but you ready your blasters. The second they come out of hiding they'll get a nasty surprise.")
        print("Eventually the spaceships cloaking device lifts, showing a brief visual through your solar-windshield. You don't even take a second glance to see who it is, and in a raging blast of your lazers you annihilate the ship. It explodes in a blooming fire.")
        print("'Well... that certainly was easier than I calculated.' observes the computer as the fires from your opponent quickly fade.")
        onward = input("Shall we continue onward to Seeplos 98? YES/NO: ")
        while onward.lower() != 'yes' and onward.lower() != 'no':
            print("Please pick an option.")
            onward = input("Shall we continue onward to Seeplos 98? YES/NO: ")
        if onward == 'yes':
            print("...")
            print("You find yourself so very thankful to get out of such a tense situation. Now you can return to your original plan.")
            print("The hyperdrive is turned back on and you are zooming toward Seeplos 98 once again.")
            if buckle:
                print("You have no more troubles going to Seeplos 98.")
                print("Good game.")
                input('Press enter to exit: ')
                exit()
            if buckle == False:
                print("...")
                print("Though, because you were so adamant on not buckling, you forgot to hold yourself against the jump and you take a hearty tumble across your ship.")
                print("Luckily you just recive some bruises and further scolding from your computer.")
                print("Otherwise, you have no more troubles going to Seeplos 98.")
                print("Good game.")
                print(" ")
                input('Press enter to exit: ')
                exit()
        elif onward == 'no':
            print("...")
            print("You decide not to head to Seeplos 98 just yet. Parking your ship you decide to take a well deserved nap instead. Seeplos 98 will be there when you wake up.")
            print("Good game.")
            print(" ")
            input('Press enter to exit: ')
            exit()

    elif first_contact.lower() == 'other':
        pole_dancing = True
        print(" ")
        print("Having experiance in rave-pole-dancing, you decide that the best way to handle the situation is to show the UFO your shmexy moves before any kind of communication.")
        glow = input("Do you go to retrieve your glow sticks? YES/NO: ")
        while glow.lower() != 'yes' and glow.lower() != 'no':
            print("That wasen't a yes or no. You picked the 'other' option, and now you need to suffer the consequences.")
            glow = input("Do you go to retrieve your glow sticks? YES/NO: ")
        if glow.lower() == 'yes':
            print(" ")
            print(f"After tearing off your shirt and pants to reveal a frilly, sparkly {color} colored one piece swimsuit, you instinctively reach for the glowstick drawer.")
            print(f"'Do- do you wear that under your clothes all the time, {first_name}?' askes your perturbed computer.")
            print("Knowing full well the computer can't handle the truth, you ingore the question, start cracking your glowsticks, and stand in front of a window.")
            pose = input("Do you pose? YES/YES: ")
            while pose.lower() != 'yes':
                print(' ')
                print("That wasen't an option.")
                pose = input("Do you pose? YES/YES: ")
            if pose.lower() == 'yes':
                print(" ")
                print("You strike an amazing pose, holding and wearing your glowsticks fabulously.")
        elif glow.lower() == 'no':
            print(" ")
            print(f"You don't need glowsticks to look amazing. Feeling exuberant, you tear off your shirt and pants to reveal a frilly, sparkly {color} colored one piece swimsuit.")
            print(f"'Do- do you wear that under your clothes all the time, {first_name}?' askes your perturbed computer.")
            print("Knowing full well the computer can't handle the truth, you ingore the question and stand in front of a window.")
            pose = input("Do you pose? YES/YES: ")
            while pose.lower() != 'yes':
                print(' ')
                print("That wasen't an option.")
                pose = input("Do you pose? YES/YES: ")
            if pose.lower() == 'yes':
                print("  ")
                print("You strike an amazing pose, feeling absolutely fabulous.")
        print("...")
        print(f"Only a few moments pass, however, before the mysterious spaceship comes out of hiding. Out of the solar-windshield you see a very frightening sight. The spaceship before you is Klezian. Belonging to an aggressive alien race that look like giant {evil_alien}s.")
        print("You nearly fall into panic, knowing full well that the Klezians will kill at any wrong move. Nevertheless, you keep your pose.")
        print("...")
        print("'Captain... my readings don't make sense. The Klezian ship doesn't match my data banks.'")


    print("...")
    print("Still befuddled by the terrifying situation, it takes you a moment to register what the computer said.")
    print("After you ask  what it meant the computer explains, 'There are Klezians on that ship, but there are so few. Usually their empire keeps a specific hierarchy and number on each ship. This one does not follow the hierarchy.'")
    print("'And,' the computer continues, 'The ship has not loaded its weapons yet. Nintynine percent of Klezian ships keep their weapons charged at all times.")
    print("Something very strange is going on. This could be a great opportunity gain the upper hand, or perhaps there was something wrong on their ship... or maybe it's a trap.")
    if pole_dancing:
        klez_maybe = input("What do you do? FIGHT/RUN/INQUIRE/DANCE: ")
    elif pole_dancing == False:
        klez_maybe = input("What do you do? FIGHT/RUN/INQUIRE: ")
while klez_maybe.lower() != 'fight' and klez_maybe.lower() != 'run' and klez_maybe.lower() != 'inquire' and klez_maybe.lower() != 'dance':
    if pole_dancing:
        klez_maybe = input("What do you do? FIGHT/RUN/INQUIRE/DANCE: ")
    elif pole_dancing == False:
        klez_maybe = input("What do you do? FIGHT/RUN/INQUIRE: ")
if klez_maybe.lower() == 'fight':
    print("...")
    if pole_dancing:
        print("Filled with confidence from your glittery one-piece, you cat-walk to the control panel, now feeling very feisty.")
    print(f"You don't want to take any risks. This is a Klezian spaceship with filthy {evil_alien}-like Klezians on it. They must have stopped you in mid-hyperspace to rob you or something horrible like that. You ready your weapons.")
    print("With a quick flash or you own lazers, the Klezian ship is quickly annihilated. It explodes in a blooming fire.")
    print("'Well... that certainly was easier than I calculated.' observes the computer as the fires from your opponent quickly fade.")
    onward = input("Shall we continue onward to Seeplos 98? YES/NO: ")
    while onward.lower() != 'yes' and onward.lower() != 'no':
        print("Please pick an option.")
        onward = input("Shall we continue onward to Seeplos 98? YES/NO: ")
    if onward == 'yes':
        print("...")
        print("You find yourself so very thankful to get out of such a tense situation. Now you can return to your original plan.")
        print("The hyperdrive is turned back on and you are zooming toward Seeplos 98 once again.")
        if buckle:
            print("You have no more troubles going to Seeplos 98.")
            print("Good game.")
            input('Press enter to exit: ')
            exit()
        if buckle == False:
            print("...")
            print("Though, because you were so adamant on not buckling, you forgot to hold yourself against the jump and you take a hearty tumble across your ship.")
            print("Luckily you just recive some bruises and further scolding from your computer.")
            print("Otherwise, you have no more troubles going to Seeplos 98.")
            print("Good game.")
            print(" ")
            input('Press enter to exit: ')
            exit()
    elif onward == 'no':
        print("...")
        print("You decide not to head to Seeplos 98 just yet. Parking your ship you decide to take a well deserved nap instead. Seeplos 98 will be there when you wake up.")
        print("Good game.")
        print(" ")
        input('Press enter to exit: ')
        exit()

elif klez_maybe.lower() == 'run':
    print("...")
    if pole_dancing:
        print("Filled with confidence from your glittery one-piece, you cat-walk to the control panel and prepare to make a run for it.")
    print(f"You just 'nope' right out of there. Thinking fast, you gun the thrusters and shoot past the spaceship full of those horrible {evil_alien}-like beasts.")
    print("Surprisingly they don't give chase, and they don't try to shoot you down. You were very lucky.")
    onward = input("Shall we continue onward to Seeplos 98? YES/NO: ")
    while onward.lower() != 'yes' and onward.lower() != 'no':
        print("Please pick an option.")
        onward = input("Shall we continue onward to Seeplos 98? YES/NO: ")
    if onward == 'yes':
        print("...")
        print("You find yourself so very thankful to get out of such a tense situation. Now you can return to your original plan.")
        print("The hyperdrive is turned back on and you are zooming toward Seeplos 98 once again.")
        if buckle:
            print("You have no more troubles going to Seeplos 98.")
            print("Good game.")
            input('Press enter to exit: ')
            exit()
        if buckle == False:
            print("...")
            print("Though, because you were so adamant on not buckling, you forgot to hold yourself against the jump and you take a hearty tumble across your ship.")
            print("Luckily you just recive some bruises and further scolding from your computer.")
            print("Otherwise, you have no more troubles going to Seeplos 98.")
            print("Good game.")
            print(" ")
            input('Press enter to exit: ')
            exit()
    elif onward == 'no':
        print("...")
        print("You decide not to head to Seeplos 98 just yet. You speed away and park your ship in a safe, hidden corner of the quadrent you are in. Here you decide to take a well deserved nap instead. Seeplos 98 will be there when you wake up.")
        print("Good game.")
        print(" ")
        input('Press enter to exit: ')
        exit()

elif klez_maybe.lower() == 'inquire':
    print("...")
    print("You are sweating and shaking with fear. But curiosity is still triumphant.")
    if pole_dancing:
        print("Filled with confidence from your glittery one-piece, you cat-walk to the control panel.")
    print("You try to open communications with the spaceship. They answer, and the screen on the controls in front of you lights up with the receiving video.")
    print(f"Upon your screen you see a terrible face. Horribly {evil_alien}-like, it stares you down, making those Klezian chatters... At the very least it doesn't seem too angry, from what you can tell.")
    print("The computer translates for you. It's a bruteish speech, but understandable enough.")
    print("...")
    print("'Greet. Important call received. We thank... Ship map broken. We want direction to location to fight.'")
    print("Your computer whispers to you 'I can confirm the GPS on their ship is not funtioning. It's not responding to my signals or their ship's.'")
    print("You ask the Klezian what it means by 'fight'. On their end a computer translates your language into chatter. It's very strange to hear your words in such a frightening lanuage... Then you wonder if they feel the same about your own language.")
    print("The Klezian answers and your computer translates again, 'We not agree with Klezian empire. We fight Klez-King... Klez-King runs to conquer galaxy. We run to NO conquer. We fight Klez-King.'")
    print("...")
    print("The Klezians seem to be claiming to be rebels to their own race. You come to find out that they want directions to the sector you were just in, as apparently there's going to be a big battle happening around there soon.")
    believe = input("Do you believe the Klezians? YES/NO: ")
    while believe.lower() != 'yes' and believe.lower() != 'no':
        print(" ")
        print("Please answer correctly.")
        believe = input("Do you believe the Klezians? YES/NO: ")
    if believe.lower() == 'yes':
        print(" ")
        print("Clearly they wouldn't have kept you alive for so long, or have flown around without proper Klezian numbers if they weren't rebels. You believe them. Even if they pulled you out of hyperspace you guess that they were just doing what they could with what they had. Perhaps not all Klezians are brutish murderers after all- which is a relieving thought.")
        print("You give them directions to their desired quadrant, wishing them luck in fighting not only their bloodthirsty leader, but their bloodthirsty stereotype.")
        print("The chatters that sound off after your words sound happy... at least you guess so. Their ship blasts off, leaving you alone in space.")
        print("'Great work Captain. This will make a very interesting entry in the records.' applauds the computer.")
        print(" ")
        print("'... But you know what really frightens me Captain?' says the computer after a moment, 'Those Klezians were heading straight for the same area as the fuel-station we nearly went to... who knows what might have happened had you decided to re-fuel.")
        print("You shiver, thinking of the Klez-King arriving at a fuel-station. What a scary thought.")
        onward = input("Shall we continue onward to Seeplos 98? YES/NO: ")
    elif believe.lower() == 'no':
        print("Clearly they ripped you out of hyperspace to trick you. You don't believe them. You've heard and seen enough about these horrible beasts that you know full well that they cannot be trusted.")
        print("You turn off the communication channel, refraining from telling them anything about what they wanted to know.")
        yeet = input("What now? FIGHT/RUN: ")
        while yeet.lower() != 'fight' and yeet.lower() != 'run':
            print('Sorry, you gotta pick either one.')
            yeet = input("What now? FIGHT/RUN: ")
        if yeet.lower() == 'fight':
            print("You ready your weapons. With a quick flash or you own lazers, the Klezian ship is quickly annihilated. It explodes in a blooming fire.")
            print("'Well... that certainly was easier than I calculated.' observes the computer as the fires from your opponent quickly fade into nothingness.")
            print("Another threat destroyed, you think to yourself.")
            onward = input("Shall we continue onward to Seeplos 98? YES/NO: ")
        elif yeet.lower() == 'run':
            print("...")
            print(f"You just 'nope' right out of there. Thinking fast, you gun the thrusters and shoot past the spaceship full of those horrible {evil_alien}-like beasts.")
            print("Surprisingly they don't give chase, and they don't try to shoot you down. You were very lucky.")
            onward = input("Shall we continue onward to Seeplos 98? YES/NO: ")

elif klez_maybe.lower() == 'dance':
    print("...")
    print("In your glittery outfit, your immediate thought is to bust some moves. Klezian or not, they will receive the show you were born to perform.")
    print("You prance around the window, giving it your all. Kicks, flips, tricks, all of it. By the end you are sweating, but still smiling.")
    print("The communications button is glowing, letting you know that they are trying to open a channel with you. You cat-walk to the control panel and hit the button.")
    print("...")
    print(f"The screen on the controls in front of you lights up with the receiving video. Upon your screen you see a terrible face. Horribly {evil_alien}-like, it stares you down, making those Klezian chatters... At the very least it doesn't seem too angry, from what you can tell.")
    print("The computer translates for you. It's a bruteish speech, but understandable enough.")
    print("...")
    print("'Greet. Important call received. We thank... Dance very good. We like. We like.")
    print("You puff out your chest triumpantly at their praises as they continue- 'Ship map broken. We want direction to location to fight.'")
    print("Your computer whispers to you 'I can confirm the GPS on their ship is not funtioning. It's not responding to my signals or their ship's.'")
    print("You ask the Klezian what it means by 'fight'. On their end a computer translates your language into chatter. It's very strange to hear your words in such a frightening lanuage... Then you wonder if they feel the same about your own language.")
    print("The Klezian answers and your computer translates again, 'We not agree with Klezian empire. We fight Klez-King... Klez-King runs to conquer galaxy. We run to NO conquer. We fight Klez-King.'")
    print("...")
    print("The Klezians seem to be claiming to be rebels to their own race. You come to find out that they want directions to the sector you were just in, as apparently there's going to be a big battle happening around there soon.")
    believe = input("Do you believe the Klezians? YES/NO: ")
    while believe.lower() != 'yes' and believe.lower() != 'no':
        print(" ")
        print("Please answer correctly.")
        believe = input("Do you believe the Klezians? YES/NO: ")
    if believe.lower() == 'yes':
        print(" ")
        print("Clearly they wouldn't have kept you alive for so long, or have flown around without proper Klezian numbers if they weren't rebels... or watched your amazing preformance. You believe them. Even if they pulled you out of hyperspace you guess that they were just doing what they could with what they had. Perhaps not all Klezians are brutish murderers after all- which is a relieving thought.")
        print("You give them directions to their desired quadrant, wishing them luck in fighting not only their bloodthirsty leader, but their bloodthirsty stereotype.")
        print("The chatters that sound off after your words sound happy... at least you guess so. Their ship blasts off, leaving you alone in space.")
        print("'Great work Captain. This will make a very interesting entry in the records.' applauds the computer.")
        print(" ")
        print(f"'But you know what really frightens me Captain?... Besides your glittery {color} onepiece...' says the computer after a moment, 'Those Klezians were heading straight for the same area as the fuel-station we nearly went to... who knows what might have happened had you decided to re-fuel.")
        print("You shiver, thinking of the Klez-King arriving at a fuel-station. What a scary thought.")
        onward = input("Shall we continue onward to Seeplos 98? YES/NO: ")
    elif believe.lower() == 'no':
        print("Clearly they ripped you out of hyperspace to trick you. You don't believe them. Even if they applauded your amazing dances, you've heard and seen enough about these horrible beasts that you know full well that they cannot be trusted.")
        print("You turn off the communication channel, refraining from telling them anything about what they wanted to know.")
        yeet = input("What now? FIGHT/RUN: ")
        while yeet.lower() != 'fight' and yeet.lower() != 'run':
            print('Sorry, you gotta pick either one.')
            yeet = input("What now? FIGHT/RUN: ")
        if yeet.lower() == 'fight':
            print("You ready your weapons. With a quick flash or you own lazers, the Klezian ship is quickly annihilated. It explodes in a blooming fire.")
            print("'Well... that certainly was easier than I calculated.' observes the computer as the fires from your opponent quickly fade into nothingness.")
            print("Another threat destroyed, you think to yourself.")
            onward = input("Shall we continue onward to Seeplos 98? YES/NO: ")
        elif yeet.lower() == 'run':
            print("...")
            print(f"You just 'nope' right out of there. After all, you need to keep your glittery {color} onepiece in one piece. Thinking fast, you gun the thrusters and shoot past the spaceship full of those horrible {evil_alien}-like beasts.")
            print("Surprisingly they don't give chase, and they don't try to shoot you down. You were very lucky.")
            onward = input("Shall we continue onward to Seeplos 98? YES/NO: ")

while onward.lower() != 'yes' and onward.lower() != 'no':
    print("Please pick an option.")
    onward = input("Shall we continue onward to Seeplos 98? YES/NO: ")
if onward == 'yes':
    print("...")
    print("You find yourself so very thankful to get out of such a tense situation. Now you can return to your original plan.")
    print("The hyperdrive is turned back on and you are zooming toward Seeplos 98 once again.")
    if buckle:
        print("You have no more troubles going to Seeplos 98.")
        print("Good game.")
        input('Press enter to exit: ')
        exit()
    if buckle == False:
        print("...")
        print("Though, because you were so adamant on not buckling, you forgot to hold yourself against the jump and you take a hearty tumble across your ship.")
        print("Luckily you just recive some bruises and further scolding from your computer.")
        print("Otherwise, you have no more troubles going to Seeplos 98.")
        print("Good game.")
        print(" ")
        input('Press enter to exit: ')
        exit()

if onward == 'no':
    print("...")
    print("You decide not to head to Seeplos 98 just yet. Parking your ship you decide to take a well deserved nap instead. Seeplos 98 will be there when you wake up.")
    print("Good game.")
    print(" ")
    input('Press enter to exit: ')
    exit()