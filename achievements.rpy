################################################################################
##
## Achievements for Ren'Py by Feniks (feniksdev.itch.io / feniksdev.com) v1.6
##
################################################################################
## This file contains code for an achievement system in Ren'Py. It is designed
## as a wrapper to the built-in achievement system, so it hooks into the
## Steam backend as well if you set up your achievement IDs the same as in
## the Steam backend.
##
## You don't have to register the achievements or anything with the backend,
## or worry about syncing - that's all automatically done for you when the
## achievements are declared and granted.
##
## To get started, declare a few achievements below. Some samples are included.
## You may also replace the `image locked_achievement` image with something
## appropriate - this image is used as the default "Locked" image for all your
## achievements unless you specify something else.
##
## Then you can make a button to go to your achievement gallery screen, e.g.
# textbutton _("Achievements") action ShowMenu("achievement_gallery")
## This will show the achievement gallery screen, declared below. You can
## further customize it however you like.
## If you click on an achievement in the gallery during development (this will
## not happen in a release build), it will toggle the achievement on/off.
## This will also let you see the achievement popup screen, similarly declared
## below. It can be customized however you like.
##
## There's also an example label you can jump to via a line like
## `jump achievement_examples` which has examples of how to grant achievements
## and track progress during gameplay.
##
## If you use this code in your projects, credit me as Feniks @ feniksdev.com
##
## Leave a comment on the tool page on itch.io or an issue on the GitHub
## if you run into any issues.
################################################################################

################################################################################
## CONFIGURATION
################################################################################
## This is a configuration value which determines whether the in-game
## achievement popup should appear when Steam is detected. Since Steam
## already has its own built-in popup, you may want to set this to False
## if you don't want to show the in-game popup alongside it.
## The in-game popup will still work on non-Steam builds, such as builds
## released DRM-free on itch.io.
define myconfig.INGAME_POPUP_WITH_STEAM = True
## The length of time the in-game popup spends hiding itself (see
## transform achievement_popout below).
define myconfig.ACHIEVEMENT_HIDE_TIME = 1.0
## True if the game should show in-game achievement popups when an
## achievement is earned. You can set this to False if you just want an
## achievement gallery screen (or just easy Steam compatibility)
## and don't want any popups.
define myconfig.SHOW_ACHIEVEMENT_POPUPS = True
## This can be set to a sound that plays when the achievement popup appears.
## None does not play a sound.
define myconfig.ACHIEVEMENT_SOUND = None # "audio/sfx/achievement.ogg"
## If the sound plays, this sets the channel it will play on. The audio
## channel plays on the sfx mixer, and can play overlapping sounds if multiple
## achievements are earned at once.
define myconfig.ACHIEVEMENT_CHANNEL = "audio"
## This is the default name and description used for hidden achievements, unless
## you provide a more specific one. See the examples below for how to do so.
define myconfig.HIDDEN_ACHIEVEMENT_NAME = _("???{#hidden_achievement_name}")
define myconfig.HIDDEN_ACHIEVEMENT_DESCRIPTION = _("???{#hidden_achievement_description}")
## How timestamps are formatted for achievements, by default.
## See https://strftime.org/ for formatting
define myconfig.DEFAULT_TIMESTAMP_FORMAT = _("%b %d, %Y @ %I:%M %p{#achievement_timestamp}")

## A callback, or list of callbacks, which are called when an achievement
## is granted. It is called with one argument, the achievement which
## was granted. It is only called if the achievement has not previously
## been earned. See the README for more information.
# define myconfig.ACHIEVEMENT_CALLBACK = []

## This is a built-in configuration value. It will set the position of
## the Steam popup. You can change this to any of the following:
## "top_left", "top_right", "bottom_left", "bottom_right"
## You may want to use this to ensure any Steam notifications don't conflict
## with the position of the built-in notification, if you're using both.
define achievement.steam_position = None

################################################################################
## DEFINING ACHIEVEMENTS
################################################################################
## Replace this with whatever locked image you want to use as the default
## for a locked achievement.
image locked_achievement = Text("?")

################################################################################
## Start of example achievement declarations and in-game examples.
## You may remove this code down to the "End of example achievement declarations"
## comment if you don't need it - they are simply examples.
################################################################################
## Example 1 ###################################################################
## This is how you declare achievements. You will use `define` and NOT
## `default`, so you can update the achievements later (you wouldn't want the
## description to be tied to a specific save file, for example).
## The order you declare achievements in is the order they will appear in the
## achievement gallery, by default.
define sample_achievement = Achievement(
    ## The human-readable name, as it'll appear in the popup and in the gallery.
    name=_("Sample Achievement"),
    ## The id is used for Steam integration, and should match whatever ID
    ## you have set up in the Steam backend (if using).
    id="sample_achievement",
    ## Description.
    description=_("This is a sample achievement."),
    ## The image used in the popup and in the gallery once this achievement
    ## is unlocked.
    unlocked_image="gui/window_icon.png",
    ## By default all achievements use the "locked_achievement" image (declared
    ## above), but if you wanted to provide a different image, this is how
    ## you would specify it. It's used in the achievement gallery when the
    ## achievement is locked.
    locked_image="locked_achievement",
    ## All achievements are hide_name=False and hide_description=False by
    ## default, but you can change either to True to hide the name or
    ## description before the achievement is unlocked. See examples 4-7
    ## below for how to do this.
    hide_name=False,
    hide_description=False,
)
## You can grant an achievement in-game with `$ sample_achievement.grant()`

## Example 2 ###################################################################
define progress_achievement = Achievement(
    name=_("Progress Achievement"),
    id="progress_achievement",
    description=_("This is an achievement with a progress bar."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=InvertMatrix()),
    ## To record progress, you need to specify a stat_max. This means you can
    ## show a progress bar with % completion towards the achievement. It is
    ## useful if, for example, you have an achievement counting how many
    ## chapters the player has completed which unlocks when they have seen all
    ## the chapters.
    stat_max=12,
    ## You can also provide a stat_modulo, which means the achievement will show
    ## a progress indicator on Steam every time the stat reaches a multiple of
    ## the modulo.
    ## Alternatively, this system also lets you set stat_update_percent instead,
    ## so if you want it to update every 10% it progresses, you can set
    # stat_update_percent=10,
    ## This is most useful for achievements with a large number of steps,
    ## like a general % completion achievement. Maybe there are 600 things to
    ## complete for the achievement, but obviously 0.1% increments are pretty
    ## meaningless so you can either set stat_modulo=60 or stat_update_percent=10
    ## and it will show progress every 60 steps or every 10%.
    ## The in-game bar/numbers will still update every increase.
    ##
    ## If your game is using the Steam backend, you can register a stat on
    ## Steamworks to associate with this achievement. This should be the same
    ## as the API Name of the stat on Steam's backend. If this is set, and
    ## Steam is detected, then the stat will be updated when progress is made
    ## towards this achievement.
    stat_id='progress_achievement_stat',
    ## This shows the progress bar in the gallery. This is True by default if
    ## you have a stat_max, but you can set it to False if you don't want to
    ## show a bar (but do want to track progress).
    show_progress_bar=True,
)
## To update progress towards completion of this achievement, you can use
# $ progress_achievement.add_progress(1)
## where 1 is how much progress is added to the stat (so, the first time it
## is called for the above example it'd be 1/12, the second it'd be 2/12, etc).
##
## Alternatively, you can directly set the progress like:
# $ progress_achievement.progress(5)
## This will directly set progress to 5, making the above example 5/12 for
## example. Alternatively, you may want to make use of the built-in "set"
## functionality, seen below.

## Example 3 ###################################################################
define set_progress_achievement = Achievement(
    name=_("Set Progress Achievement"),
    id="set_progress_achievement",
    description=_("This is an achievement with progress but no bar."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=HueMatrix(270)),
    ## This sets a stat to progress towards
    stat_max=3,
    show_progress_bar=False, # Don't show the progress bar in the gallery
    # (though it still has a stat that it tracks)
)
## Besides the add_progress and progress methods described above, you can also
## use the add_set_progress method to add a value to a set that's tied to this
## achievement. Sets are unique - so if you try to add the same value twice, it
## only ends up in the set once. This means you don't have to check if something
## is already in the set before adding it.
## You can use this to track unique flags towards progressing this achievement.
## For example, say you add a good, bad, and neutral ending to your game.
## At those endings, you'd have one of the following lines:
## $ set_progress_achievement.add_set_progress("good_end")
## $ set_progress_achievement.add_set_progress("bad_end")
## $ set_progress_achievement.add_set_progress("neutral_end")
## When the player has seen all 3 endings, the achievement's set will have 3
## unique values in it, so the achievement will automatically unlock as soon as
## they get the third one (it doesn't matter what order they see them in).
## Note that the set is not limited to the stat_max - you could add 10 unique
## values to it, but it'll unlock the achievement after it has 3 unique values.
## This can be helpful if you have, say, 20 collectibles in your game but
## only want to require 15 of them for the achievement.
## See the example label after Example 8 for some in-script examples
## of what this might look like.

## Example 4 ###################################################################
## This achievement is "hidden", that is, its name and description appear as
## ??? in the achievement gallery until it is unlocked.
define hidden_achievement = Achievement(
    name=_("Hidden Achievement"),
    id="hidden_achievement",
    description=_("This hidden achievement hides both the name and description."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=BrightnessMatrix(-1.0)),
    ## The important bit that hides the name and description
    hide_name=True, hide_description=True,
)

## Example 5 ###################################################################
define hidden_description = Achievement(
    name=_("Hidden Description"),
    id="hidden_description",
    description=_("This hidden achievement hides only the description."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=SepiaMatrix()),
    hide_description=True, ## The important bit that hides only the description
)

## Example 6 ###################################################################
## This achievement unlocks automatically when the other two hidden achievements
## are unlocked. This is set up via myconfig.ACHIEVEMENT_CALLBACK earlier in
## the file.
define hidden_double_unlock = Achievement(
    name=_("You found it"),
    id="hidden3",
    description=_("This achievement unlocks automatically when the other two hidden achievements are unlocked."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=ContrastMatrix(0.0)),
    hide_name=True, ## Hide the name
    ## Besides just setting hide_description=True to set it to "???", you can
    ## optionally provide your own custom description here, which is only
    ## shown until the achievement is unlocked (then it shows the regular
    ## description).
    hide_description=_("Try unlocking the other two hidden achievements before this one."),
)

## Example 7 ###################################################################
## This achievement has a hidden name but not a hidden description.
define hidden_name_only = Achievement(
    name=_("Hidden Name"),
    id="hidden_name_only",
    description=_("This achievement hides only the name."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=HueMatrix(90)),
    # Use a custom name while the achievement is locked
    hide_name=_("Secret Achievement"),
    hide_description=False, # Don't hide the description
)

## Example 8 ###################################################################
## This -2 makes sure it's declared before the other achievements. This is
## so it shows up first in the list even though it's defined all the way down
## here.
define -2 all_achievements = Achievement(
    name=_("Platinum Achievement"),
    id="platinum_achievement",
    description=_("Congrats! You unlocked every achievement!"),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=BrightnessMatrix(1.0)),
    hide_description=_("Get all other achievements."),
)

## This is an example of what granting achievements and recording progress
## will look like in-script. You can remove this label if you don't need it.
label achievement_examples():
    ## For this demonstration, we reset all achievements first.
    ## Generally you wouldn't do this in-game except for testing.
    $ Achievement.reset()
    "Here are some examples of granting achievements during the game."
    $ sample_achievement.grant()
    "First up: the sample achievement."
    "Next, a progress achievement. This one needs [progress_achievement.stat_max] steps to complete. You have [progress_achievement.stat_progress] steps completed."
    menu achievement_example_add_progress:
        "You currently have [progress_achievement.stat_progress] steps completed."
        "Add 1 step":
            $ progress_achievement.add_progress(1)
            "Added 1 step. You now have [progress_achievement.stat_progress] steps completed."
            jump achievement_example_add_progress
        "Add 4 steps":
            $ progress_achievement.add_progress(4)
            "Added 4 steps. You now have [progress_achievement.stat_progress] steps completed."
            jump achievement_example_add_progress
        "Set progress to 5":
            $ progress_achievement.progress(5)
            "Set progress to 5. You now have [progress_achievement.stat_progress] steps completed. Note that you can't reverse progress - if your progress is higher than 5, it won't be reduced to 5."
            jump achievement_example_add_progress
        "Reset this achievement's progress":
            $ progress_achievement.clear()
            "Reset progress. You now have [progress_achievement.stat_progress] steps completed."
            jump achievement_example_add_progress
        "Done adding progress":
            pass
    "Note that the progress you add is {i}not{/i} rollback or repeat-safe! If you roll back, you can add more progress. You will also add more progress picking the same option multiple times."
    "We can fix that with the next type of progress progression: using sets."
    "This achievement uses a set to track unique progress towards the achievement."
    "You don't have to do anything special to use it; just set a stat_max and use the add_set_progress method."
    menu achievement_example_set_progress:
        "You currently have [set_progress_achievement.stat_progress] unique steps completed."
        "See the Good End":
            $ set_progress_achievement.add_set_progress("good_end")
            "You saw the good end! You now have [set_progress_achievement.stat_progress] unique steps completed."
            jump achievement_example_set_progress
        "See the Bad End":
            $ set_progress_achievement.add_set_progress("bad_end")
            "You saw the bad end! You now have [set_progress_achievement.stat_progress] unique steps completed."
            jump achievement_example_set_progress
        "See the Neutral End":
            $ set_progress_achievement.add_set_progress("neutral_end")
            "You saw the neutral end! You now have [set_progress_achievement.stat_progress] unique steps completed."
            jump achievement_example_set_progress
        "See the second Bad End":
            $ set_progress_achievement.add_set_progress("bad_end2")
            "You saw the second bad end! You now have [set_progress_achievement.stat_progress] unique steps completed."
            jump achievement_example_set_progress
        "Reset this achievement's progress":
            $ set_progress_achievement.clear()
        "Done adding set progress":
            pass
    "This set progress {i}is{/i} rollback safe. If you roll back or choose the same ending over and over, it will not count towards the achievement's completion multiple times."
    "Note also that there are 4 possible values that can be added to the set, but the achievement only requires 3 of them to be added to unlock."
    "The rest of the achievements are fairly straightforward to achieve."
    menu get_remaining_achievements:
        "Unlock the hidden achievement" if not hidden_achievement.has():
            $ hidden_achievement.grant()
            "You unlocked the hidden achievement!"
            jump get_remaining_achievements
        "Unlock the hidden description achievement" if not hidden_description.has():
            $ hidden_description.grant()
            "You unlocked the hidden description achievement!"
            jump get_remaining_achievements
        "Unlock the hidden name only achievement" if not hidden_name_only.has():
            $ hidden_name_only.grant()
            "You unlocked the hidden name only achievement!"
            jump get_remaining_achievements
        "Start over and reset achievement progress.":
            $ Achievement.reset()
            "All achievements have been reset. You can now start over and earn them again."
            jump achievement_examples
        "I'm done with achievements":
            "I hope this helped you understand how to use achievements in Ren'Py!"
            return
    return
################################################################################
## End of example achievement declarations and in-game examples.
################################################################################

## ── ACT 1: SCATTERED ANGELS ──────────────────────────────────────────────────

define first_meal_of_many = Achievement(
    name=_("First Meal of Many"),
    id="first_meal_of_many",
    description=_("Share your first meal on campus."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=SepiaMatrix()),
)

define no_favorites = Achievement(
    name=_("I swear i have no favorites!!"),
    id="no_favorites",
    description=_("Gravitate toward the exact same cat twice in a row."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#F4A261")),
    hide_description=True,
)

define freedom_or_loneliness = Achievement(
    name=_("Freedom or Loneliness?"),
    id="freedom_or_loneliness",
    description=_("Refuse to join the RU heist, yet end up with them anyway."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#B8C0FF")),
    hide_description=True,
)

define here_comes_the_angels = Achievement(
    name=_("Here Comes the Angels"),
    id="here_comes_the_angels",
    description=_("Complete Act 1."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#E2ECE9")),
)

## ── ACT 2: RUPTURES ACROSS MEMORIES ──────────────────────────────────────────

define a_new_face = Achievement(
    name=_("A New Face"),
    id="a_new_face",
    description=_("Cross paths with another stray."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#6E8B74")),
)

define to_each_their_needs = Achievement(
    name=_("To Each According to Their Needs..."),
    id="to_each_their_needs",
    description=_("Help two quiet hearts find comfort in each other."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#D8E2DC")),
    hide_description=True,
)

define partners_in_chaos = Achievement(
    name=_("Partners In Chaos, Running For Love"),
    id="partners_in_chaos",
    description=_("Give two chaotic souls the push they needed."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#FFAE00")),
    hide_description=True,
)

define solitary_heart = Achievement(
    name=_("A Solitary Heart"),
    id="solitary_heart",
    description=_("Keep your distance—neither nuzzling nor nudging anyone."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#6C757D")),
    hide_name=_("???"),
    hide_description=_("Walk through the chaos entirely on your own."),
)

define act2_again = Achievement(
    name=_("AGAIN???"),
    id="act2_again",
    description=_("Complete Act 2."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=HueMatrix(190)),
)

## ── ACT 3: ACROSS OUR LOVELY REVERIE ─────────────────────────────────────────

define ever_gracious = Achievement(
    name=_("Ever Gracious"),
    id="ever_gracious",
    description=_("Search for Mila."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#FFFFFF")),
    hide_name=_("???"),
    hide_description=_("Follow one of the four."),
)

define run_away_again = Achievement(
    name=_("Run Away, Run Again"),
    id="run_away_again",
    description=_("Search for Juju."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#FFDD8C")),
    hide_name=_("???"),
    hide_description=_("Follow one of the four."),
)

define chaos_lives_on = Achievement(
    name=_("The Chaos Lives On"),
    id="chaos_lives_on",
    description=_("Search for Artur."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#FF8800")),
    hide_name=_("???"),
    hide_description=_("Follow one of the four."),
)

define beyond_shadows = Achievement(
    name=_("Beyond Shadows"),
    id="beyond_shadows",
    description=_("Search for Lynx."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#7D8597")),
    hide_name=_("???"),
    hide_description=_("Follow one of the four."),
)

define curtaincall_closer = Achievement(
    name=_("The Curtaincall Drawing Closer"),
    id="curtaincall_closer",
    description=_("Give in to hunger without waiting."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#9E2A2B")),
    hide_name=True,
    hide_description=True,
)

## ── ACT-AGNOSTIC: RELATIONSHIP TIER 1 (+3 RL) ────────────────────────────────

define beyond_the_veil = Achievement(
    name=_("Beyond the Veil"),
    id="beyond_the_veil",
    description=_("Reach +3 affinity with Lynx."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#525252")),
    hide_description=True,
)

define got_you = Achievement(
    name=_("Got You!"),
    id="got_you",
    description=_("Reach +3 affinity with Juju."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#FFE5A5")),
    hide_description=True,
)

define ever_lovely = Achievement(
    name=_("Ever Lovely"),
    id="ever_lovely",
    description=_("Reach +3 affinity with Mila."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#F8F9FA")),
    hide_description=True,
)

define memorable_one = Achievement(
    name=_("Memorable One"),
    id="memorable_one",
    description=_("Reach +3 affinity with Artur."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#FFB703")),
    hide_description=True,
)

## ── ACT-AGNOSTIC: RELATIONSHIP TIER 2 (+5 RL) ────────────────────────────────

define moth_and_moon = Achievement(
    name=_("Be my Moth, And I Shall be Your Moon"),
    id="moth_and_moon",
    description=_("Reach +5 affinity with Lynx."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#3D405B")),
    hide_name=True,
    hide_description=True,
)

define lend_your_light = Achievement(
    name=_("Lend me Your Light, But not as Quick"),
    id="lend_your_light",
    description=_("Reach +5 affinity with Juju."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#F2CC8F")),
    hide_name=True,
    hide_description=True,
)

define reflect_forever = Achievement(
    name=_("And Thus, I Shall Reflect Forever"),
    id="reflect_forever",
    description=_("Reach +5 affinity with Mila."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#EAE2B7")),
    hide_name=True,
    hide_description=True,
)

define beauty_in_reverie = Achievement(
    name=_("Even on The Reverie, I See Your Beauty"),
    id="beauty_in_reverie",
    description=_("Reach +5 affinity with Artur."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#E07A5F")),
    hide_name=True,
    hide_description=True,
)

## ── VIVIENNE AFFINITY (+3 / +5 RL) ───────────────────────────────────────────

define quiet_company = Achievement(
    name=_("Quiet Company"),
    id="quiet_company",
    description=_("Reach +3 affinity with Vivienne."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#2D3834")),
    hide_description=True,
)

define beneath_the_spots = Achievement(
    name=_("Beneath the Stars, A Spot For Us"),
    id="beneath_the_spots",
    description=_("Reach +5 affinity with Vivienne."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#4A5D57")),
    hide_name=True,
    hide_description=True,
)

## ── ACT 3 MECHANICS & PAIRINGS ───────────────────────────────────────────────

define love_at_last = Achievement(
    name=_("Love, At Last."),
    id="love_at_last",
    description=_("Share a quiet nap at the edge of the world with Vivienne."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#A8DADC")),
    hide_name=True,
    hide_description=True,
)

define defying_fate = Achievement(
    name=_("Defying Fate"),
    id="defying_fate",
    description=_("Survive all four draws of the rose roulette."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#E63946")),
    hide_name=True,
    hide_description=True,
)

define a_petal_too_far = Achievement(
    name=_("A Petal Too Far"),
    id="a_petal_too_far",
    description=_("Draw the lily petal."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#F4F1DE")),
    hide_name=True,
    hide_description=True,
)

define nobody_left_behind = Achievement(
    name=_("Nobody Gets Left Behind"),
    id="nobody_left_behind",
    description=_("Rescue Juju, Mila, and Artur in time."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#52B788")),
    hide_description=True,
)

define too_slow = Achievement(
    name=_("Butterfingers"),
    id="too_slow",
    description=_("Let all three get taken away."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#6C757D")),
    hide_description=True,
)

define professional_cupid = Achievement(
    name=_("Professional Cupid"),
    id="professional_cupid",
    description=_("Play matchmaker between Katie and Vivienne."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#FF758F")),
    hide_description=True,
)

define unbiased_shipper = Achievement(
    name=_("Totally Unbiased"),
    id="unbiased_shipper",
    description=_("Declare ViviLynx the superior ship."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#8D99AE")),
    hide_description=True,
)

define chaotic_match = Achievement(
    name=_("Sweet & Chaotic"),
    id="chaotic_match",
    description=_("Declare MilArtur the superior ship."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#F77F00")),
    hide_description=True,
)

define inseparable_duo = Achievement(
    name=_("Inseparable Duo"),
    id="inseparable_duo",
    description=_("Declare JujuKat the superior ship."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#FCBF49")),
    hide_description=True,
)

## ── ACT 4: META-HORROR & MILESTONES ──────────────────────────────────────────

define golden_lily = Achievement(
    name=_("Project Golden Lily"),
    id="golden_lily",
    description=_("Follow Mila into the dark."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#FFD166")),
    hide_name=True,
    hide_description=True,
)

define not_my_burden = Achievement(
    name=_("Not My Burden"),
    id="not_my_burden",
    description=_("Refuse the lily and run away."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#495057")),
    hide_name=True,
    hide_description=True,
)

define angel_at_worlds_edge = Achievement(
    name=_("Angel at the World's Edge"),
    id="angel_at_worlds_edge",
    description=_("Keep fighting until the end."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#ADB5BD")),
    hide_name=True,
    hide_description=True,
)

define runtime_error = Achievement(
    name=_("RuntimeError: Lynx"),
    id="runtime_error",
    description=_("Break the story from the inside."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=InvertMatrix()),
    hide_name=True,
    hide_description=True,
)

## ── ENDINGS ──────────────────────────────────────────────────────────────────

define ending_dream_realized = Achievement(
    name=_("The Dream Realized"),
    id="ending_dream_realized",
    description=_("Wake up together and reclaim your lives."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#90BE6D")),
    hide_name=True,
    hide_description=True,
)

define ending_graveyard = Achievement(
    name=_("Graveyard of Dreamers"),
    id="ending_graveyard",
    description=_("Watch the festival burn to ashes."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#D62828")),
    hide_name=True,
    hide_description=True,
)

define ending_death_of_grace = Achievement(
    name=_("The Death of Grace"),
    id="ending_death_of_grace",
    description=_("Witness the dominoes fall one by one."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#6D597A")),
    hide_name=True,
    hide_description=True,
)

define ending_partners_in_death = Achievement(
    name=_("Partners in Death"),
    id="ending_partners_in_death",
    description=_("Find peace together, apart from the world."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#457B9D")),
    hide_name=True,
    hide_description=True,
)

define ending_requiem_for_love = Achievement(
    name=_("Requiem for Love"),
    id="ending_requiem_for_love",
    description=_("Wake up knowing not everyone made it back."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#B5838D")),
    hide_name=True,
    hide_description=True,
)

define ending_final_elegy = Achievement(
    name=_("Our Final Elegy"),
    id="ending_final_elegy",
    description=_("Survive the reverie, no matter what it cost."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=TintMatrix("#8E9AAF")),
    hide_name=True,
    hide_description=True,
)

## ── PLATINUM TROPHY ──────────────────────────────────────────────────────────

define all_witnesses = Achievement(
    name=_("A Toast For All Those Who Remain - Rejoice Once More, Oh Children!"),
    id="all_witnesses",
    description=_("Unlock every achievement in A Cat's Dream."),
    unlocked_image=Transform("gui/window_icon.png", matrixcolor=InvertMatrix()),
    hide_description=_("???"),
)

define myconfig.ACHIEVEMENT_CALLBACK = [
    LinkedAchievement(all_witnesses='all')
]

init 100 python:
    Achievement.all_achievements[:] = [
        first_meal_of_many,
        no_favorites,
        freedom_or_loneliness,
        here_comes_the_angels,
        a_new_face,
        to_each_their_needs,
        partners_in_chaos,
        solitary_heart,
        act2_again,
        ever_gracious,
        run_away_again,
        chaos_lives_on,
        beyond_shadows,
        curtaincall_closer,
        love_at_last,
        defying_fate,
        a_petal_too_far,
        nobody_left_behind,
        too_slow,
        professional_cupid,
        unbiased_shipper,
        chaotic_match,
        inseparable_duo,
        golden_lily,
        not_my_burden,
        angel_at_worlds_edge,
        runtime_error,
        beyond_the_veil,
        got_you,
        ever_lovely,
        memorable_one,
        quiet_company,
        moth_and_moon,
        lend_your_light,
        reflect_forever,
        beauty_in_reverie,
        beneath_the_spots,
        ending_dream_realized,
        ending_graveyard,
        ending_death_of_grace,
        ending_partners_in_death,
        ending_requiem_for_love,
        ending_final_elegy,
        all_witnesses,
    ]
    Achievement.achievement_dict.clear()
    Achievement.achievement_dict.update(
        (a.id, a) for a in Achievement.all_achievements
    )

    def check_rl_achievements():
        if lynx_rl >= 3:
            beyond_the_veil.grant()
        if juju_rl >= 3:
            got_you.grant()
        if mila_rl >= 3:
            ever_lovely.grant()
        if artur_rl >= 3:
            memorable_one.grant()
        if vivienne_rl >= 3:
            quiet_company.grant()
        if lynx_rl >= 5:
            moth_and_moon.grant()
        if juju_rl >= 5:
            lend_your_light.grant()
        if mila_rl >= 5:
            reflect_forever.grant()
        if artur_rl >= 5:
            beauty_in_reverie.grant()
        if vivienne_rl >= 5:
            beneath_the_spots.grant()

################################################################################
## SCREENS
################################################################################
## POPUP SCREEN
################################################################################
screen achievement_popup(a, tag, num):

    zorder 190

    default achievement_yoffset = num*170

    frame:
        style_prefix 'achieve_popup'
        at achievement_popout()
        yoffset achievement_yoffset
        has hbox
        add a.unlocked_image:
            fit "contain" ysize 95 align (0.5, 0.5)
        vbox:
            text a.name
            text a.description size 25

    timer 5.0 action [Hide("achievement_popup"),
            Show('finish_animating_achievement', num=num, _tag=tag+"1")]

style achieve_popup_frame:
    is confirm_frame
    align (0.0, 0.0)
style achieve_popup_hbox:
    spacing 10
style achieve_popup_vbox:
    spacing 2
style achieve_popup_text:
    is text


transform achievement_popout():
    on show:
        xpos 0.0 xanchor 1.0
        easein_back 1.0 xpos 0.0 xanchor 0.0
    on hide, replaced:
        easeout_back myconfig.ACHIEVEMENT_HIDE_TIME xpos 0.0 xanchor 1.0

################################################################################
## ACHIEVEMENT GALLERY SCREEN
################################################################################
screen achievement_gallery():
    tag menu

    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background

    add VBox(Transform("#292835", ysize=110), "#21212db2")

    textbutton _("Return") action Return() align (1.0, 1.0)
    viewport:
        mousewheel True draggable True pagekeys True
        scrollbars "vertical"
        xalign 0.5 yalign 0.5
        xsize int(config.screen_width*0.6) ysize int(config.screen_height*0.7)
        xfill False yfill False
        has vbox
        spacing 20

        for a in Achievement.all_achievements:
            button:
                style_prefix 'achievement'
                if config.developer:
                    action a.Toggle()
                else:
                    action NullAction()
                has hbox
                if a.idle_img:
                    fixed:
                        align (0.5, 0.5)
                        xysize (155, 155)
                        add a.idle_img fit "scale-down" ysize 155 align (0.5, 0.5)
                else:
                    null width -10
                vbox:
                    label a.name
                    text a.description
                    if a.has():
                        text a.timestamp size 22
                    elif a.stat_max and a.show_progress_bar:
                        fixed:
                            fit_first True
                            bar value a.stat_progress range a.stat_max:
                                style 'achievement_bar'
                            text "[a.stat_progress]/[a.stat_max]":
                                style_suffix "progress_text"

        null height 100

    $ earned = Achievement.num_earned()
    $ total = Achievement.num_total()
    $ pct = int((earned / float(total)) * 100) if total > 0 else 0

    label __("Achievements: ") + "{earned}/{total} ({pct}%)".format(
            earned=earned, total=total, pct=pct):
        text_size 52 xalign 0.5 text_color "#f93c3e" top_padding 15

style achievement_button:
    size_group 'achievement'
    xmaximum 750
style achievement_label:
    padding (2, 2)
style achievement_label_text:
    size 40 color "#ff8335"
style achievement_hbox:
    spacing 10
style achievement_vbox:
    spacing 2
style achievement_bar:
    xmaximum 600