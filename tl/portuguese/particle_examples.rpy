# TODO: Translation updated at 2026-11-30 18:39

# game/particle_examples.rpy:62
translate portuguese test_particles_ae883ce8:

    # "Welcome to Immersive Particle VFX for Ren'Py!"
    ""

# game/particle_examples.rpy:63
translate portuguese test_particles_9d8922d4:

    # "This label has a general walkthrough of the different particle features, as well as specific examples for different particle effects."
    ""

# game/particle_examples.rpy:64
translate portuguese test_particles_395e4ab4:

    # "All choices loop back around to this menu."
    ""

# game/particle_examples.rpy:229
translate portuguese test_particles_image_amount_size_4e15708c:

    # "At its most basic, particle effects will have an image (for the particles), an amount of particles to display on the screen, and a particle_size for the size of the image."
    ""

# game/particle_examples.rpy:231
translate portuguese test_particles_image_amount_size_e6e84fa4:

    # "We'll show particles on top of this backdrop to make them easier to see."
    ""

# game/particle_examples.rpy:233
translate portuguese test_particles_image_amount_size_9fe2c23a:

    # "This example uses the \"npckc_leaf_birch_2\" image, set to be 50x50 pixels in size."
    ""

# game/particle_examples.rpy:234
translate portuguese test_particles_image_amount_size_cbcea97f:

    # "So, {b}particle_size=50{/b}. This means the particles spawn 50 pixels off the edge of the particle area before they start moving."
    ""

# game/particle_examples.rpy:235
translate portuguese test_particles_image_amount_size_a01588ec:

    # "{b}amount=10{/b}, which means there are 10 particles on the screen. Feel free to count them!"
    ""

# game/particle_examples.rpy:237
translate portuguese test_particles_image_amount_size_2698c074:

    # "If we increase the count to 100, you'll see significantly more particles."
    ""

# game/particle_examples.rpy:239
translate portuguese test_particles_image_amount_size_a896d8c6:

    # "If we set particle_size to 0, you'll notice that the particles spawn inside the particle area now, rather than \"offscreen\"."
    ""

# game/particle_examples.rpy:244
translate portuguese test_particles_image_amount_size_c2844985:

    # "Instead of just one image, you can also provide ImmersiveParticles with a list of images. It will randomly select one of the images for every new particle."
    ""

# game/particle_examples.rpy:245
translate portuguese test_particles_image_amount_size_1e85f3c4:

    # "Note that more particle images takes up more memory than just having one particle image. So, for very small background images, it's usually more performant to just use one particle image."
    ""

# game/particle_examples.rpy:248
translate portuguese test_particles_image_amount_size_80b4fe87:

    # "You can also provide animated images as a particle, including ATL animations with randomness."
    ""

# game/particle_examples.rpy:249
translate portuguese test_particles_image_amount_size_a7642bcc:

    # "Animated particles are more costly to render than non-animated particles, so it's best used for particles closer to the foreground, and you can have a larger number of smaller static particles in the background."
    ""

# game/particle_examples.rpy:250
translate portuguese test_particles_image_amount_size_70951fe0:

    # "That's all for this walkthrough!"
    ""

# game/particle_examples.rpy:255
translate portuguese test_particles_speed_0751f1c4:

    # "When particles are on-screen, they're generally moving in some direction or another."
    ""

# game/particle_examples.rpy:256
translate portuguese test_particles_speed_6816a49a:

    # "You can specify what this direction is with the various speed parameters. First, we'll look at {b}xspeed{/b} and {b}yspeed{/b}, which specify how fast the particles move in the x and y directions, respectively."
    ""

# game/particle_examples.rpy:259
translate portuguese test_particles_speed_71854af3:

    # "These particles have xspeed=0 and yspeed=200. That means they're falling 200 pixels per second straight down."
    ""

# game/particle_examples.rpy:262
translate portuguese test_particles_speed_78c33fe1:

    # "If we change xspeed to 200, the particles will also move 200 pixels to the right every second. Combined with yspeed=200, this means the particles are moving diagonally down and right."
    ""

# game/particle_examples.rpy:265
translate portuguese test_particles_speed_44cebd5f:

    # "You can use negative speeds also. Negative yspeed moves particles up, and negative xspeed moves particles to the left."
    ""

# game/particle_examples.rpy:266
translate portuguese test_particles_speed_db668bb8:

    # "But, having just one speed is pretty uninteresting and unrealistic for a lot of effects. So, you can provide a range of speeds instead by passing in two numbers."
    ""

# game/particle_examples.rpy:269
translate portuguese test_particles_speed_2fef01c6:

    # "For example, these particles have a yspeed of 200, and {b}xspeed=(-100, 100){/b}. This means that all the particles are falling down at 200 pixels per second, but the xspeed is chosen randomly between -100 and 100."
    ""

# game/particle_examples.rpy:270
translate portuguese test_particles_speed_31dfe0ad:

    # "It can be *any* value within those ranges - including zero. So, some particles will fall more to the left, some more to the right, and some straight down."
    ""

# game/particle_examples.rpy:273
translate portuguese test_particles_speed_214e441b:

    # "If we also set {b}yspeed=(150, 250){/b}, we get a lot of variation in falling speeds and horizontal movement."
    ""

# game/particle_examples.rpy:276
translate portuguese test_particles_speed_86d00606:

    # "Particles also have {b}yacceleration{/b} and {b}xacceleration{/b}. Positive numbers will speed a particle up in the direction it's travelling, and negative numbers will slow it down."
    ""

# game/particle_examples.rpy:279
translate portuguese test_particles_speed_12a5a61c:

    # "For this base particles class, negative acceleration is capped so that particles will always get to the other side of the area before their speed hits 0."
    ""

# game/particle_examples.rpy:282
translate portuguese test_particles_speed_c3011938:

    # "This is true even for very high negative acceleration values, and for particles going at different speeds."
    ""

# game/particle_examples.rpy:285
translate portuguese test_particles_speed_028edca7:

    # "Besides xspeed and yspeed, you can also specify how fast particles are going using {b}velocity{/b} and {b}angle{/b}."
    ""

# game/particle_examples.rpy:286
translate portuguese test_particles_speed_d5d4b983:

    # "Here, the particles have velocity=200 and angle=180, which results in them going 200px per second straight down, like {b}yspeed=200{b} did."
    ""

# game/particle_examples.rpy:289
translate portuguese test_particles_speed_8650f51b:

    # "The angle has 0 degrees at 12:00 (if you imagine the angle to be the hands of the clock). So, {b}angle=90{/b} will make the particles move from left to right (3:00)."
    ""

# game/particle_examples.rpy:292
translate portuguese test_particles_speed_0217b0fa:

    # "As with xspeed and yspeed, you can provide a range of values to both velocity and angle. Here, {b}angle=(100, 130){/b}."
    ""

# game/particle_examples.rpy:293
translate portuguese test_particles_speed_c64067c2:

    # "Note that this results in different movement than if we'd set xspeed and yspeed to ranges, because the velocity is constant at 200."
    ""

# game/particle_examples.rpy:296
translate portuguese test_particles_speed_027bd882:

    # "You can provide a range of values to velocity as well. Here, {b}velocity=(150, 250){/b} and {b}angle=125{/b}."
    ""

# game/particle_examples.rpy:299
translate portuguese test_particles_speed_e414c21c:

    # "Finally, you can also provide {b}acceleration{/b} to particles with velocity and an angle."
    ""

# game/particle_examples.rpy:302
translate portuguese test_particles_speed_e1f0c1a1:

    # "As with xacceleration and yacceleration, positive numbers speed the particle up, and negative numbers slow it down. It will always reach the end of the screen before its speed hits 0."
    ""

# game/particle_examples.rpy:305
translate portuguese test_particles_speed_a7ce7478:

    # "You can also provide xacceleration and yacceleration separately, which can result in some unique movement."
    ""

# game/particle_examples.rpy:306
translate portuguese test_particles_speed_7d35aa88:

    # "That's all for speed, velocity, and acceleration!"
    ""

# game/particle_examples.rpy:311
translate portuguese test_particles_slow_fast_delay_31358953:

    # "Particles come with several properties to adjust how they get on-screen. By default, particles will spawn at a steady rate until they reach the specified amount."
    ""

# game/particle_examples.rpy:314
translate portuguese test_particles_slow_fast_delay_02e6d663:

    # "This is what that looks like."
    ""

# game/particle_examples.rpy:317
translate portuguese test_particles_slow_fast_delay_92b65863:

    # "However, at higher particle counts, and slower speeds, this can look a bit like a \"sheet\" coming down."
    ""

# game/particle_examples.rpy:320
translate portuguese test_particles_slow_fast_delay_ea099c46:

    # "To fix this, there is a {b}slow_start{/b} property. It's playing now."
    ""

# game/particle_examples.rpy:321
translate portuguese test_particles_slow_fast_delay_7babf484:

    # "This is a number of seconds, during which the number of particles added will be gradually ramped up."
    ""

# game/particle_examples.rpy:322
translate portuguese test_particles_slow_fast_delay_a3fd741c:

    # "You can adjust this ramp with {b}slow_start_ramp{/b}. 1 is linear, and higher numbers will have a heavier bias towards starting particles near the end."
    ""

# game/particle_examples.rpy:323
translate portuguese test_particles_slow_fast_delay_64339c44:

    # "{b}slow_start{/b} needs to be at least as long as it takes a particle to clear the screen, or else you won't see much of a difference in how it starts. If your particles seem to be coming down in a sheet, try setting {b}slow_start{/b} to a higher number."
    ""

# game/particle_examples.rpy:326
translate portuguese test_particles_slow_fast_delay_565cd2e7:

    # "Besides slow start and regular start, you can also instantly begin particles on-screen with {b}fast=True{/b}."
    ""

# game/particle_examples.rpy:329
translate portuguese test_particles_slow_fast_delay_c1cf816d:

    # "Finally, if you have a small particle count, you might want to use {b}delay{/b} to prevent your particles from restarting immediately after they go offscreen (as seen here)."
    ""

# game/particle_examples.rpy:332
translate portuguese test_particles_slow_fast_delay_91507b9b:

    # "With {b}delay=1.0{/b}, particles will wait a second before they get restarted."
    ""

# game/particle_examples.rpy:333
translate portuguese test_particles_slow_fast_delay_ec98d7e3:

    # "And that's all for this tutorial!"
    ""

# game/particle_examples.rpy:338
translate portuguese test_particles_distribution_29811ba2:

    # "By default, whenever the particle animation receives a range of numbers, like {b}xspeed=(-10, 10){/b}, it will pick a number within that range, and all numbers have equal likelihood of being chosen."
    ""

# game/particle_examples.rpy:341
translate portuguese test_particles_distribution_c0712523:

    # "The same goes for the starting position of a particle - all possible positions are equally likely to be chosen."
    ""

# game/particle_examples.rpy:342
translate portuguese test_particles_distribution_163d4c3c:

    # "If you want to adjust the odds certain numbers are chosen, you can use a distribution function. This is a function that receives two numbers (the upper and lower range) and returns a number in that range."
    ""

# game/particle_examples.rpy:343
translate portuguese test_particles_distribution_2aa5eec6:

    # "Three functions are built-in: \"linear\", the default, weights all options equally."
    ""

# game/particle_examples.rpy:346
translate portuguese test_particles_distribution_6278b613:

    # "If you set {b}distribution=\"gaussian\"{/b}, then the starting positions in the middle will be more likely than the ones at the edges."
    ""

# game/particle_examples.rpy:349
translate portuguese test_particles_distribution_bc828448:

    # "{b}distribution=\"arcsine\"{/b} is the opposite - the starting position is more likely to be at the extremes than in the middle."
    ""

# game/particle_examples.rpy:352
translate portuguese test_particles_distribution_bc6938d4:

    # "Besides supplying {b}distribution{/b} for the particle starting position, you can also provide a distribution to any of the other parameters that take ranges, such as speed, acceleration, angle, or delay."
    ""

# game/particle_examples.rpy:353
translate portuguese test_particles_distribution_69b71e67:

    # "To do so, simply pass in the distribution function or name of an existing distribution function as the third argument, after your lower and upper range."
    ""

# game/particle_examples.rpy:354
translate portuguese test_particles_distribution_640ade4e:

    # "So, the animation showing now has {b}xspeed=(-200, 200, \"arcsine\"){/b}. That means speeds are more likely to be 200 or -200, and less likely to be 0."
    ""

# game/particle_examples.rpy:355
translate portuguese test_particles_distribution_f8f8d141:

    # "The parameters unique to FlutterParticles, like {b}flutter_xtime{/b} and {b}damp_yflutter{/b} all take parameters in this format also."
    ""

# game/particle_examples.rpy:356
translate portuguese test_particles_distribution_19e0eca3:

    # "That's all for distribution functions."
    ""

# game/particle_examples.rpy:363
translate portuguese test_particles_start_positions_bd6937db:

    # "By default, particles only start at the edges of the screen."
    ""

# game/particle_examples.rpy:366
translate portuguese test_particles_start_positions_4e106cbf:

    # "However, you can also provide \"origin points\" to particles, to start them at specific locations."
    ""

# game/particle_examples.rpy:369
translate portuguese test_particles_start_positions_7a6daa56:

    # "{b}origin_points{/b} can be a list of (xpos, ypos) positions where particles can start, or you can also provide a dictionary."
    ""

# game/particle_examples.rpy:373
translate portuguese test_particles_start_positions_d4b6b718:

    # "The dictionary takes {b}x_min{/b}, {b}x_max{/b}, {b}y_min{/b} and {b}y_max{/b} values, which are valid ranges for the particle to start in."
    ""

# game/particle_examples.rpy:375
translate portuguese test_particles_start_positions_506a58e8:

    # "In the current example, particles can spawn in this box here."
    ""

# game/particle_examples.rpy:380
translate portuguese test_particles_start_positions_45ba2afe:

    # "You can also provide a distribution function to the dictionary, or a function where you'll do the math yourself on where to place particles."
    ""

# game/particle_examples.rpy:383
translate portuguese test_particles_start_positions_38a255c7:

    # "The origin points dictionary can also be provided a {b}hotspots{/b} key, which takes a list of (x, y, width, height) tuples."
    ""

# game/particle_examples.rpy:389
translate portuguese test_particles_start_positions_3a2462cb:

    # "These hotspots act like miniature particle areas, though new particles will be distributed across the particle areas. The odds are higher for a larger hotspot to get a new particle."
    ""

# game/particle_examples.rpy:395
translate portuguese test_particles_start_positions_42d77481:

    # "Another property related to start positions is {b}position_variance{/b}."
    ""

# game/particle_examples.rpy:396
translate portuguese test_particles_start_positions_64bb12e2:

    # "This is a good property to use for very high particle amounts, and fast speeds, when multiple particles may need to spawn on the same update cycle."
    ""

# game/particle_examples.rpy:397
translate portuguese test_particles_start_positions_84a8abaa:

    # "{b}position_variance{/b} will slightly adjust the starting position of particles so they're not all starting exactly lined up at the edge of the particle area. It takes a number of seconds to \"rewind\" the animation to give it a slightly offset starting position."
    ""

# game/particle_examples.rpy:398
translate portuguese test_particles_start_positions_62ab9e22:

    # "The rewind time is randomized between 0 and {b}position_variance{/b} seconds."
    ""

# game/particle_examples.rpy:402
translate portuguese test_particles_start_positions_73a167db:

    # "Occasionally, you may need to use {b}force_direction{/b} to determine which direction particles should primarily be falling from."
    ""

# game/particle_examples.rpy:406
translate portuguese test_particles_start_positions_17ea0f2c:

    # "Generally, the animation will automatically determine the primary direction of particles based on their speeds. This influences which edge the particles spawn from when fast=False."
    ""

# game/particle_examples.rpy:407
translate portuguese test_particles_start_positions_2cfc12f1:

    # "However, if the particles are not coming from the direction you want, you can force it with {b}force_direction=\"vertical\"{/b} or {b}force_direction=\"horizontal\"{/b}."
    ""

# game/particle_examples.rpy:410
translate portuguese test_particles_start_positions_c0d8dc05:

    # "Finally, there's a property called {b}enter_exit_from_sides{/b}. This is useful if you're using multiple particle animations for layering an effect, and you don't want particles to spawn in or out from the sides of the animation."
    ""

# game/particle_examples.rpy:411
translate portuguese test_particles_start_positions_470ce5ee:

    # "We'll remove the cropped sides of the backdrop to demonstrate. Here's the default setting, where particles can spawn in and out from the edges."
    ""

# game/particle_examples.rpy:415
translate portuguese test_particles_start_positions_23aa14d2:

    # "This version of the animation will not spawn or despawn from the sides. It always waits to clear the top/bottom edge (because this is a vertical animation - if it was horizontal, the opposite would be true). You can see this leaves a gap."
    ""

# game/particle_examples.rpy:419
translate portuguese test_particles_start_positions_31a1268d:

    # "Normally you wouldn't want this setting, unless your particles are mostly falling straight down and you have this animation on-screen where the sides are visible (so it would be jarring to have a particle appear or disappear suddenly)."
    ""

# game/particle_examples.rpy:420
translate portuguese test_particles_start_positions_59ec49dd:

    # "That's all for this tutorial on starting positions."
    ""

# game/particle_examples.rpy:427
translate portuguese test_particles_masks_static_a32d4953:

    # "Sometimes you may want your particles to fade in or out at the edges instead of appearing from \"offscreen\" or in a particular spawn location."
    ""

# game/particle_examples.rpy:430
translate portuguese test_particles_masks_static_13b248f4:

    # "You can do so with {b}mask_borders{/b} and {b}circular_mask{/b}. This animation has {b}mask_borders=(0, 150){/b}, so the left/right borders are 0 and the top/right 150."
    ""

# game/particle_examples.rpy:431
translate portuguese test_particles_masks_static_26c17a55:

    # "That means the top/bottom 150 pixels have a mask applied to make particles fade in and out."
    ""

# game/particle_examples.rpy:434
translate portuguese test_particles_masks_static_be4c9981:

    # "With {b}circular_mask=True{/b} and {b}mask_borders=150{/b}, the mask becomes circular in shape."
    ""

# game/particle_examples.rpy:436
translate portuguese test_particles_masks_static_1eb2a9c9:

    # "Another feature of these particles is that you can automatically create static images alongside the usual particle animation. You can use the configuration values at the top of this file to adjust the default behaviour."
    ""

# game/particle_examples.rpy:438
translate portuguese test_particles_masks_static_16ce9984:

    # "You can also override any of the defaults. For this animation, it will simply freeze when we turn on {b}test_particles_off{/b}. This is because it has the properties {b}create_static=True{/b} and {b}static_condition=\"test_particles_off\"{/b}."
    ""

# game/particle_examples.rpy:439
translate portuguese test_particles_masks_static_78df6ade:

    # "You might notice, though, that this also froze all the rotating particles in the exact same position. We can fix this with {b}num_frames{/b} and {b}frame_time_range{/b}."
    ""

# game/particle_examples.rpy:442
translate portuguese test_particles_masks_static_93a3b4c7:

    # "{b}num_frames{/b} is the number of distinct \"frames\" we want to capture in the static version. Lower numbers are easier on calculation, but it's static, so higher numbers shouldn't noticeably impact performance. We'll go with {b}num_frames=6{/b}."
    ""

# game/particle_examples.rpy:443
translate portuguese test_particles_masks_static_04d6e7d5:

    # "{b}frame_time_range{/b} is the time period during which those frames are captured. If you have an actual frame-by-frame animation, this would be the total time it takes until the animation loops, e.g. (0.0, 0.6)."
    ""

# game/particle_examples.rpy:444
translate portuguese test_particles_masks_static_8298dc55:

    # "Here, the animations tend to be around 3-6 seconds, so we'll go with {b}frame_time_range=(0.0, 3.0){/b}."
    ""

# game/particle_examples.rpy:445
translate portuguese test_particles_masks_static_f56765b2:

    # "You might want to set the lower range higher than 0 for some animations, such as animations which fade in and out, so you don't capture frames of the animation when it's invisible."
    ""

# game/particle_examples.rpy:447
translate portuguese test_particles_masks_static_d0a9cbac:

    # "If you want, you can also provide ImmersiveParticles with a specific image to use if the condition is fulfilled with {b}static_displayable{/b} e.g. {b}static_displayable=Null(){/b} or {b}static_displayable=\"static_petal_image\"{/b}"
    ""

# game/particle_examples.rpy:451
translate portuguese test_particles_masks_static_1eae796c:

    # "This image will just show one giant petal if the static condition is True."
    ""

# game/particle_examples.rpy:453
translate portuguese test_particles_masks_static_c2b7b91f:

    # "That's all for masks and static images!"
    ""

# game/particle_examples.rpy:460
translate portuguese test_flutter_particles_6bc96b72:

    # "This tool also comes with two new particle kinds, built off of the base ImmersiveParticles class. The first is FlutterParticles."
    ""

# game/particle_examples.rpy:461
translate portuguese test_flutter_particles_429594ab:

    # "As you can see, they come with additional movement options that make particles flutter back and forth on a sine curve."
    ""

# game/particle_examples.rpy:465
translate portuguese test_flutter_particles_51c5f793:

    # "To define the flutter movement, there are several properties. First is {b}flutter_width{/b} and {b}flutter_height{/b}, which specify the width/height of the fluttering motion."
    ""

# game/particle_examples.rpy:466
translate portuguese test_flutter_particles_0dfb833d:

    # "Here, it's represented by the red box. You can see all particles flutter back and forth within this area."
    ""

# game/particle_examples.rpy:469
translate portuguese test_flutter_particles_1c16a5cf:

    # "You can adjust how fast it goes back and forth with {b}flutter_xtime{/b} and {b}flutter_ytime{/b}. Here it's set to {b}flutter_xtime=3.0{/b}, so it takes 3 seconds to go back and forth and return to the center."
    ""

# game/particle_examples.rpy:472
translate portuguese test_flutter_particles_3f4f515e:

    # "Smaller numbers, like 1.0, make it go back and forth much more quickly."
    ""

# game/particle_examples.rpy:475
translate portuguese test_flutter_particles_4bfd690b:

    # "As with most movement properties, flutter_width/height and flutter_x/y_time all take a range of numbers, or a range of numbers + a distribution function."
    ""

# game/particle_examples.rpy:479
translate portuguese test_flutter_particles_c9d4a2e1:

    # "There is also {b}damp_xflutter{/b} and {b}damp_yflutter{/b}, which can dampen fluttering motion over time, or un-dampen it. Positive numbers (0.0-1.0) mean the particle flutters less over time - 1.0 means zero fluttering at the end."
    ""

# game/particle_examples.rpy:483
translate portuguese test_flutter_particles_10a2b394:

    # "And negative numbers (-1.0-0.0) mean the particle starts off with less fluttering and flutters more as it falls. {b}damp_xflutter=-0.8{/b} seen here means the particle flutters only 20%% of its usual amount at the start."
    ""

# game/particle_examples.rpy:487
translate portuguese test_flutter_particles_ef8c9d4e:

    # "The flutter xtime and ytime also have acceleration and deceleration via {b}flutter_xacceleration{/b} and {b}flutter_yacceleration{/b}. Positive numbers increase the time it takes to complete a flutter cycle."
    ""

# game/particle_examples.rpy:490
translate portuguese test_flutter_particles_2a2764cc:

    # "On the other hand, negative numbers will decrease the time it takes to complete a flutter cycle, which has the effect of \"speeding up\" the fluttering motion over time."
    ""

# game/particle_examples.rpy:496
translate portuguese test_flutter_particles_6037b1fb:

    # "Flutter particles also have a special property \"start_anywhere\", which will let particles spawn in anywhere on the screen."
    ""

# game/particle_examples.rpy:497
translate portuguese test_flutter_particles_20e2c4e6:

    # "If you use this property, may also want to provide a {b}lifetime{/b} so the particles can be replaced when the lifetime is up."
    ""

# game/particle_examples.rpy:498
translate portuguese test_flutter_particles_dea2fdbf:

    # "This is great for effects that fade in and out, such as fireflies."
    ""

# game/particle_examples.rpy:499
translate portuguese test_flutter_particles_a5276c8a:

    # "And that's all for flutter particles!"
    ""

# game/particle_examples.rpy:507
translate portuguese test_perspective_particles_2be729bf:

    # "The third particle animation variant is called PerspectiveParticles. It creates particles in \"stages\", so they look like they get farther away the higher the ypos."
    ""

# game/particle_examples.rpy:510
translate portuguese test_perspective_particles_5e01a278:

    # "For example, this animation has {b}stages=2{/b}. The min_scale is set to 0.25, and the max_scale to 0.75, so the particles appear at 25%% size on the top half, and 75%% size on the bottom half."
    ""

# game/particle_examples.rpy:512
translate portuguese test_perspective_particles_7ac17b21:

    # "For perspective particles, you need to provide a {b}lifetime{/b} for how long the particle should be on screen before it disappears. This animation has 6 frames at 0.04s apiece, so its lifetime is 0.04*6=0.24"
    ""

# game/particle_examples.rpy:515
translate portuguese test_perspective_particles_0a7db37b:

    # "You may also want to set {b}distribute_fast_start{/b} to 0.24 (the length of the animation) to ensure that particles do not all begin on the same animation frame, as seen here."
    ""

# game/particle_examples.rpy:519
translate portuguese test_perspective_particles_c986653f:

    # "You should also set num_frames if you're going to use static versions of these particles, to make sure the particles do not freeze on the same frame. Here, {b}num_frames=6{/b}."
    ""

# game/particle_examples.rpy:521
translate portuguese test_perspective_particles_502b8af1:

    # "You don't have to provide {b}frame_time_range{/b} if the particle's lifetime or distribute_fast_start number can be used instead. Otherwise, it works as described earlier."
    ""

# game/particle_examples.rpy:524
translate portuguese test_perspective_particles_007b2a48:

    # "Perspective particles can also be provided {b}origin_points{/b} as described earlier."
    ""

# game/particle_examples.rpy:530
translate portuguese test_perspective_particles_cc01bb59:

    # "Though, you may find the {b}hotspots{/b} key for an {b}origin_points{/b} dictionary the most helpful. The height of the particle area for size distribution will be automatically calculated based on the hotspot areas."
    ""

# game/particle_examples.rpy:537
translate portuguese test_perspective_particles_8ea70dc5:

    # "This means you can use the image location picker to select areas where your particles will spawn, which will allow you to avoid obstacles like trees or fences in your foreground without cutting them out in an image editor."
    ""

# game/particle_examples.rpy:538
translate portuguese test_perspective_particles_0b2037b0:

    # "And that's all for perspective particles! They're best used with animations like the rain splashes to add some depth to your background animations."
    ""

# game/particle_examples.rpy:598
translate portuguese test_particles_snow_967ea8db:

    # "Here is a snow example. It's made up of multiple layers that we'll look at one by one."
    ""

# game/particle_examples.rpy:599
translate portuguese test_particles_snow_d11710b9:

    # "Adding some flutter_width will help the snow movement look more natural."
    ""

# game/particle_examples.rpy:603
translate portuguese test_particles_snow_801b76f5:

    # "First, the background layer. This should be made up of the smallest particles, falling at the slowest speeds."
    ""

# game/particle_examples.rpy:604
translate portuguese test_particles_snow_39d04821:

    # "It's also good if you use the masking tools or foreground elements to prevent the snow from falling all the way to the bottom of the screen."
    ""

# game/particle_examples.rpy:605
translate portuguese test_particles_snow_dc06ab24:

    # "This is to give the impression that it's positioned farther back, and hitting the ground off in the distance."
    ""

# game/particle_examples.rpy:608
translate portuguese test_particles_snow_8d67a8a7:

    # "Next is the midground layer. These particles fall a bit faster, and disappear a bit later than the background particles."
    ""

# game/particle_examples.rpy:611
translate portuguese test_particles_snow_72dfe34f:

    # "Next is a second midground layer, with the fastest particles yet."
    ""

# game/particle_examples.rpy:614
translate portuguese test_particles_snow_f9b7b856:

    # "And finally, the foreground. This layer only has a few particles, with start times on a delay."
    ""

# game/particle_examples.rpy:615
translate portuguese test_particles_snow_95ec653c:

    # "Its particles are the biggest and closest to the camera, and they have some ATL applied to them for added interest."
    ""

# game/particle_examples.rpy:681
translate portuguese test_particles_campfire_c4e28171:

    # "Here we have a mock campfire."
    ""

# game/particle_examples.rpy:685
translate portuguese test_particles_campfire_c2ec88af:

    # "It uses three different effects. First, there's the smoke. It's actually made up of the snow particles! Just really, really transparent."
    ""

# game/particle_examples.rpy:690
translate portuguese test_particles_campfire_304eb3dc:

    # "If we turn up the opacity, you can see what's happening a bit more clearly."
    ""

# game/particle_examples.rpy:691
translate portuguese test_particles_campfire_c436cb14:

    # "There are 500 particles, in fact. Because they're so transparent, when they stack up, they create interesting shapes."
    ""

# game/particle_examples.rpy:695
translate portuguese test_particles_campfire_0abc0efe:

    # "In particular, these particles have a very low yacceleration so that they slow down as they rise. They also have three origin points behind the campfire image."
    ""

# game/particle_examples.rpy:698
translate portuguese test_particles_campfire_41fea14f:

    # "Next are the sparks. These are fast moving flutter particles that come in shades of yellow and orange - recoloured from the included dust particles."
    ""

# game/particle_examples.rpy:699
translate portuguese test_particles_campfire_455ed10f:

    # "It has a single origin point behind the campfire and includes some fluttering motion that's undampened over time. They have positive yacceleration to move faster over time."
    ""

# game/particle_examples.rpy:702
translate portuguese test_particles_campfire_d2671b50:

    # "Finally, the glowing campfire uses matrixcolor to tint the colour between reds and yellows in a flickering cycle."
    ""

# game/particle_examples.rpy:703
translate portuguese test_particles_campfire_9650153b:

    # "You can make a mask of your fire asset to achieve this effect and put the particles behind the flames."
    ""

# game/particle_examples.rpy:820
translate portuguese test_particles_leaves_e64d5060:

    # "Leaves benefit greatly from fluttering motion. I also suggest adding some rotation and or x/yzoom adjustments to the largest leaf images."
    ""

# game/particle_examples.rpy:821
translate portuguese test_particles_leaves_9243c080:

    # "What will also elevate this effect is layering, particularly if you're able to mask out your trees to put the farthest back leaves behind some of them."
    ""

# game/particle_examples.rpy:827
translate portuguese test_particles_leaves_61395534:

    # "This backmost layer has the most leaves, falling the slowest. They disappear earlier, at the 'horizon line.'"
    ""

# game/particle_examples.rpy:834
translate portuguese test_particles_leaves_f59ce04b:

    # "These two middle layers have more leaves, falling faster."
    ""

# game/particle_examples.rpy:839
translate portuguese test_particles_leaves_77279d6c:

    # "And finally, the full-screen leaves cover the whole screen height."
    ""

# game/particle_examples.rpy:901
translate portuguese test_particles_fireflies_23e9f23e:

    # "The key to these fireflies is in the layering."
    ""

# game/particle_examples.rpy:904
translate portuguese test_particles_fireflies_f9476bd8:

    # "Layer 1 has the smallest particles, moving the slowest, and with the highest number."
    ""

# game/particle_examples.rpy:906
translate portuguese test_particles_fireflies_86bac612:

    # "Layer 2 has bigger particles, moving a bit faster, and with a lower number."
    ""

# game/particle_examples.rpy:908
translate portuguese test_particles_fireflies_1e82fe33:

    # "Layer 3 has only 2 particles, added on a delay, with the most movement."
    ""

# game/particle_examples.rpy:917
translate portuguese test_particles_fireflies_eda29661:

    # "Depending on your background, you can adjust the xysize of these animations also so the fireflies appear to only be at a certain height."
    ""

# game/particle_examples.rpy:958
translate portuguese test_particles_rain_82d59be0:

    # "For rain, it really helps if you can add rain splashes around your background."
    ""

# game/particle_examples.rpy:959
translate portuguese test_particles_rain_f8606091:

    # "Often this means mapping out rectangles where you can put the particles, or making a mask to apply to the particles so they only appear in certain areas."
    ""

# game/particle_examples.rpy:960
translate portuguese test_particles_rain_163b918b:

    # "If you use AlphaMask, be sure to set the xysize of the splash animation to the xysize of the mask image."
    ""

# game/particle_examples.rpy:964
translate portuguese test_particles_rain_69ffa3b5:

    # "Try different splash animations for different surfaces also. Some look better on wet surfaces, and others on dry or uneven surfaces."
    ""

# game/particle_examples.rpy:967
translate portuguese test_particles_rain_5b4fce1e:

    # "As per usual, layering is also helpful."
    ""

# game/particle_examples.rpy:970
translate portuguese test_particles_rain_a4d4d264:

    # "In particular, if you want heavier rain, don't just speed up the particles, but also increase the yzoom of your particle image. Otherwise, your particles will look like dotted lines."
    ""

# game/particle_examples.rpy:973
translate portuguese test_particles_rain_b939dcee:

    # "If you make the particle longer instead, it looks like it's motion blurred from how fast it's falling."
    "Se você alongar a partícula, ela parecerá borrada pelo movimento por causa da velocidade da queda."

translate portuguese strings:

    # game/particle_examples.rpy:66
    old "Walkthroughs"
    new "Tutoriais"

    # game/particle_examples.rpy:69
    old "Image, amount, and particle_size"
    new "Imagem, quantidade e particle_size"

    # game/particle_examples.rpy:72
    old "Speed, velocity, and acceleration"
    new "Velocidade, rapidez e aceleração"

    # game/particle_examples.rpy:75
    old "Slow start, fast, and delay"
    new "Início lento, rápido e atraso"

    # game/particle_examples.rpy:78
    old "Distribution functions"
    new "Funções de distribuição"

    # game/particle_examples.rpy:81
    old "Start positions"
    new "Posições iniciais"

    # game/particle_examples.rpy:84
    old "Masks and static images"
    new "Máscaras e imagens estáticas"

    # game/particle_examples.rpy:87
    old "Flutter Particles"
    new "Partículas flutuantes"

    # game/particle_examples.rpy:90
    old "Perspective Particles"
    new "Partículas em perspectiva"

    # game/particle_examples.rpy:93
    old "-> Particle Examples"
    new "-> Exemplos de partículas"

    # game/particle_examples.rpy:100
    old "Falling snow"
    new "Neve caindo"

    # game/particle_examples.rpy:102
    old "Campfire smoke and sparks"
    new "Fumaça e faíscas de uma fogueira"

    # game/particle_examples.rpy:104
    old "Falling leaves"
    new "Folhas caindo"

    # game/particle_examples.rpy:106
    old "Fireflies"
    new "Vaga-lumes"

    # game/particle_examples.rpy:108
    old "Rain"
    new "Chuva"

    # game/particle_examples.rpy:110
    old "-> Back to walkthroughs"
    new "-> Voltar aos tutoriais"

