# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define hornet = Character("Hornet", color="#c8b8d0")
define pale_king = Character("The Pale King", color="#d4c97a")

# Additional characters used in Scene 1 & 2
define elderbug = Character("Elderbug", color="#a29b84")
define villager = Character("Villager", color="#9fb7c8")
define infected = Character("Infected", color="#f3a654")
define narrator = Character(None)

image knight neutral = Transform("knight neutral.png", zoom=0.4)
image hornet silhouette = Transform("hornet silhouette.png", zoom=0.7)
image hornet neutral = Transform("hornet neutral.png", zoom=0.7, xoffset=-250, yoffset=100, xzoom=-1)

# Small state for branching touches
default nodded = False
default turned_away = False
default hesitated = False

# The game starts here.

label start:
    jump prologue


# --- Prologue: route into scenes ---
label prologue:
    jump scene_1


# --- Scene 1: Arrival at Dirtmouth ---
label scene_1:

    play music "dirtmouth.mp3"

    scene bg dirtmouth:
        zoom 1.8
    show knight neutral at left

    narrator "The wind moves like a memory across the cliff. Dirtmouth breathes, small and brittle."

    show elderbug neutral at right
    elderbug "You there, haven't seen your kind 'round these parts before."
    
    narrator "You do not answer."

    elderbug "You do not speak, I see."

    elderbug "You look like you've come for the well."

    menu:
        "Remain silent.":
            $ nodded = False
            $ turned_away = False
            narrator "You keep your face still. The town reads you like a book with blank pages."
        "Nod.":
            $ nodded = True
            narrator "You incline your head a fraction. It's small, but it is an answer."
            elderbug "Hmm."
        "Turn away.":
            $ turned_away = True
            narrator "You turn your shoulders to the path you came from — then, slowly, follow them instead."

    elderbug "Come, let me show you the way."

    # Walk to the well (use simple transitions)
    play sound "footsteps_gravel.ogg"
    narrator "The elder walks ahead of you. The village is quiet and desolate."

    show bg well_entrance:
        zoom 1.0

    elderbug "Many go down, but very few returns. If it is something that you seek in the depths... take care, little one."

    pause 0.8

    narrator "The well's mouth is an old wound in the earth. A chain hangs from the darkness."

    # Transition to Scene 2
    hide elderbug
    hide knight
    with fade
    jump scene_2


# --- Scene 2: The First Broken Mind ---
label scene_2:
    play music "crossroads.mp3" fadein 0.2
    scene bg ruins_corridor
    show knight neutral at center
    narrator "The air below is colder. The light peels away until only shadows remain. It smells wrong."

    # Introduce infected citizen
    show infected neutral at right
    infected "Light... light... it hurts..."
    narrator "The voice is not a voice you expect from a passerby. It buckles somewhere between a plea and a threat."

    menu:
        "Strike quickly.":
            $ hesitated = False
            narrator "You lift your nail and cut the motion cleanly."
            play sound "nail_strike.ogg"
            narrator "The blade finds the chitin. Orange sparks bloom and die."
        "Hesitate.":
            $ hesitated = True
            narrator "For a heartbeat you hesitate, something old and unsure flickering in your chest."
            play sound "infected_lunge.ogg"
            narrator "The bug lunges — not with malice but with the fierce confusion of pain — and you move."
            play sound "nail_strike.ogg"

    infected "…thank… you…"

    narrator "The final breath is small. For a moment the orange glow falters and seems almost like a candle extinguished."

    hide infected with dissolve

    if hesitated:
        narrator "You taste the unease of what you've done. The line between mercy and murder blurs, and you wonder who decides."

    # A silhouette watches from above
    show hornet neutral at left with dissolve
    play sound "silk_twine.ogg"
    hornet "So... you returned."

    stop music fadeout 0.6

    # Prepare for the Hornet test / Scene 3
    jump scene_3


# --- Scene 3: Hallownest ---
label scene_3:
    play music "hallownest.mp3" fadein 0.2

    # Add a background image named "bg hallownest.png" or "bg hallownest.jpg"
    # to the images directory to replace the placeholder.
    scene bg hallownest:
        zoom 1.5

    # Add a sprite named "hornet neutral.png" to the images directory.
    show hornet neutral at center

    hornet "In the past, long ago. The civilization of Hallownest thrives."

    hornet "Its citizens prosper under the leadership of the Pale King, a being of immense power that bestowed upon the bugs of Hallownest intelligence and free will."

    hornet "For many long years, Hallownest became a beacon in the known world of bugs, with its advanced technologies and great living standards of the bugs."

    hornet "But, one day, an ancient being of envy, the great light, Radiance, shattered the peace of Hallownest."

    hornet "The Radiance infected those with intelligence, bending their will to her whims. The free will that the Pale King had given to them became their own undoing."

    hornet "Desperate, and on the brink of defeat, the Pale King set out on his final and most ambitious project — to create a hollow vessel, and seal the Radiance within it."

    hide hornet
    show pale_king neutral at center:
        zoom 1.3

    pale_king "No mind to think."

    pale_king "No will to break."

    pale_king "No voice to cry suffering."

    pale_king "Born of God and Void."

    pale_king "You shall seal the blinding light that plagues their dreams."

    pale_king "You are the Vessel."

    pale_king "You are the Hollow Knight."
    
    hide pale_king
    show hornet neutral at center

    hornet "With the help of the White Lady, from the essence of the void, he created millions of vessels — or, in a truer sense of the word, children."

    hornet "He sought the purest of them all. Any trace of impurity, and the vessel was discarded, forgotten in the deepest pit of Hallownest."

    hornet "Until finally, he found the Pure Vessel, upon whom he bestowed the mantle of The Hollow Knight."

    hornet "But the truth is, he was never truly hollow. For, in fact, he was made impure by his admiration for his father."

    hornet "But, you already knew this, don't you, little ghost?"

    hornet "Do you remember that day, long ago, when you climbed out of the void?"

    hornet "If you truly seek to finish your purpose — if the little void of a soul that you have truly calls you to save this ruined civilization and defeat the Radiance — then you must get stronger!"

    hornet "Seek powers hidden within the ruins, and seek me again. I will aid you in defeating the great threat."

    jump scene_4

# --- Scene 4: The Journey ---

label scene_4:

    play music "journey.mp3" fadein 0.5

    scene bg ruins_corridor

    show knight neutral at center

    narrator "And so the journey begins."

    narrator "Through the forgotten crossroads, through the ruins of a once-great kingdom, you wander."

    narrator "Ruined streets whisper stories of a civilization long gone."

    narrator "The bugs that remain wander aimlessly, their minds consumed by the blinding light."

    narrator "Yet you persist."

    narrator "You grow stronger."

    narrator "Power hidden within the depths of Hallownest slowly reveals itself."

    narrator "Ancient abilities, forgotten relics, fragments of a past life."

    narrator "Each victory brings you closer to the truth."

    pause 0.5

    narrator "But the deeper you descend, the heavier the air becomes."

    narrator "The infection spreads like wildfire."

    narrator "The kingdom itself seems to resist your presence."

    narrator "As though it remembers what you were."

    pause 0.5

    narrator "Eventually, your journey leads you back to where it all began."

    stop music fadeout 1.0

    scene bg black_egg_outside

    narrator "The Black Egg Temple."

    narrator "The place where the Hollow Knight waits."

    pause 1.0

    jump scene_5


# --- Scene 5: Black Egg Temple ---

label scene_5:

    play music "hallownest.mp3" fadein 1.0

    scene bg black_egg_inside:
        zoom 2

    narrator "The temple stands silent."

    narrator "For countless years, the seal has held."

    narrator "But time erodes even the strongest of chains."

    pause 0.5

    narrator "The blinding light pulses from within."

    narrator "The Radiance still stirs."

    pause 1.0

    show hornet neutral at left with dissolve

    hornet "So, you have come this far."

    hornet "Stronger than before."

    if hesitated:
        hornet "Yet I wonder… do you still hesitate?"

        hornet "To carry this burden, one must abandon doubt."

    hornet "The fate of Hallownest now rests upon your shoulders."

    hornet "Beyond this temple lies the Hollow Knight."

    hornet "The vessel that was meant to seal the Radiance forever."

    hornet "But the seal is weakening."

    hornet "If nothing is done, the infection will consume what little remains of this kingdom."

    pause 0.5

    hornet "You understand what must be done."

    hornet "Defeat the Hollow Knight."

    hornet "And take its place."

    pause 1.0

    narrator "The words hang heavy in the air."

    narrator "To save Hallownest..."

    narrator "You must become its prison."

    narrator "But, is that the only choice you have?"

    pause 1.0

    hornet "This is the final test, little ghost."

    hornet "Go."

    hornet "Fulfill your purpose."

    hide hornet with dissolve

    pause 1.0

    narrator "You step forward."

    narrator "Toward the chained figure at the heart of the temple."

    narrator "Toward your fate."

    pause 1.0

    narrator "The Hollow Knight slowly lifts its head."

    narrator "The chains tremble."

    narrator "The battle begins."

    stop music fadeout 2.0

    return