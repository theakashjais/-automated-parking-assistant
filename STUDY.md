# Four weeks of practice · 2 hours each

Each week spend 30 minutes reading, 60 minutes experimenting and 30 minutes explaining your findings aloud. Change one value at a time in a copy. Run python3 build.py and reload demo.html after each change. Restore defaults before running the baseline tests.

## 1 · Why the car turns

Play the open bay scenario. Pause when steering changes to zero. Sketch the rear axle, the circle centre and the final heading. Find advance() and plan(). Calculate the arc length using πR/2 and add the straight distance. Explain why a negative steering angle produces a positive yaw change in reverse.

## 2 · Why the car stops

Find BUFFER. Predict what happens at 0.15 m and 0.35 m. Compare the three scenarios in results.csv. Calculate the obstacle gap from the final rear axle y coordinate minus 0.9 m minus the obstacle's near edge at −3.5 m. Explain why the width check alone cannot guarantee clearance.

## 3 · Where the model fails

In simulate(), replace the initial yaw of zero with 3*pi/180. Keep the steering plan unchanged. Record the outcome and the final x coordinate. Explain why an open-loop plan cannot correct this error. Describe how feedback from the measured pose could help.

## 4 · Interview rehearsal

Run python3 -m unittest -v. Pick a test and explain what regression it catches. Record a 90-second walkthrough showing the normal run and the obstacle case. Mention your own experiment, the AI-assisted starting point and one limitation. Be ready to explain why an instantaneous stop cannot predict braking distance.
