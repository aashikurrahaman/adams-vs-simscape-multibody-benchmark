# Adams View or Simscape Multibody? A benchmark on three textbook problems

*M1 International Master in Transportation and Energy, INSA Hauts-de-France · Industrial-based project (MITE 1) · October 2025 to January 2026*

Multibody simulation programs predict how mechanisms move: car suspensions, landing gear, robot arms. Two of the most widely used are **MSC Adams View** (Hexagon's at the time; Adams is now a Cadence product) and **Simscape Multibody** (MathWorks). In Adams you build the mechanism from 3D geometry; in Simscape Multibody you connect blocks inside Simulink. In this project our team of four built the same three problems in both programs. We compared the results, how easy each model was to set up, and what each tool does best, so that upcoming students and engineers can pick the right tool for their work.

This page summarises the 40-page technical note we handed in. It also adds a check I made later: I read the curves back off our report's charts and compared both programs with the hand calculation.

| | |
|---|---|
| **Team** | Nirav Prajapati, Ashikur Rahaman, Patrick Jones Rajabarlow, Dhiman Chandra Sarker |
| **Supervisor** | Mr Tarik Sadat |
| **Period** | 15 October 2025 to 30 January 2026 (report and defence on 30 January 2026) |
| **Software** | MSC Adams View 2025.1 Student Edition; MATLAB and Simulink with Simscape Multibody (academic licence) |
| **What we delivered** | A 40-page technical note, including a beginner's tutorial for both programs; an A0 project poster; an oral defence |

## In short

- We modelled three problems with identical geometry, materials and friction in both programs: a **steel ball dropped onto a plate**, the **same ball launched at 60°**, and a **steel block sliding down a slope**.
- Both programs reproduce the textbook answers. The launched ball, for example, peaks at 1.10 m after 0.44 s and lands back on the plate after 0.88 s in both; the hand calculation gives 1.106 m, 0.441 s and 0.883 s.
- Our recommendation: use **Adams View for purely mechanical studies** (contact, 3D geometry, a CAD-like workflow) and **Simscape Multibody when the mechanism is designed together with its controller**.
- Going back over the charts for this page, I found three things our report did not say:
  1. **Neither model actually bounces.** The restitution part of the drop test was never really tested.
  2. **On the slope, the two programs most likely plotted different things.** Adams plotted the block's speed along the slope; Simscape most likely plotted only its horizontal part. That would explain why our report found Adams "slightly faster". Compared like for like, both follow the hand calculation, and every run implies a friction coefficient between 0.298 and 0.300, against the 0.3 we entered.
  3. **The two drop models were not quite identical.** The ball fell 0.90 m before touching the plate in Adams and 0.85 m in Simscape.

## Why compare these two programs?

Both programs solve the same physics, Newton's laws for rigid bodies joined together, but they come from different worlds.

- **Adams View** works like a CAD program. You draw the parts in 3D, join them, and add contacts, forces and motions. Its integrators, GSTIFF and WSTIFF, are designed for the stiff equations that sudden contact produces. It is an established tool in the automotive and aerospace industries, for suspensions, landing gear and engine mechanisms.
- **Simscape Multibody** (formerly SimMechanics) builds the same model from blocks connected in Simulink. It assembles the equations of motion and hands them to MATLAB's solvers: ode45 for smooth motion, ode15s for stiff problems such as collisions. Because the controller can sit in the same diagram as the mechanism, it is a common choice in robotics and mechatronics.

Our university gave us both programs, but we had no head-to-head comparison telling us which one is more accurate, or easier to use, for the same mechanical model. So we built the same three problems in both programs and kept every physical parameter identical.

## The three test problems

![The three test problems](figures/benchmark_cases.svg)

*Figure 1. The three problems (my drawing, not to scale).*

| | 1 Drop | 2 Launch | 3 Slope |
|---|---|---|---|
| **Moving body** | Steel ball, radius 0.1 m (32.9 kg) | The same ball | Steel cube, 0.1 m (7.85 kg) |
| **Start** | At rest, centre 1.0 m up | 5 m/s at 60°: 2.50 m/s across, 4.33 m/s up | At rest on a 10.0 × 1.0 × 0.1 m steel plate |
| **Contact** | Ball on a fixed steel plate | The ball lands on the plate | Cube on the plate, static and dynamic friction coefficient both 0.3 |
| **What we compared** | Height against time | Height against time | Speed against time at 17°, 20° and 22°, and the angle at which the block starts to slide |

All bodies are steel (7850 kg/m³) and gravity is 9.81 m/s² in both programs.

## How each program builds the model

| Step | Simscape Multibody | Adams View |
|---|---|---|
| **Set-up** | World Frame, Mechanism Configuration (gravity) and Solver Configuration blocks | A new model with gravity and units; parts are drawn in the 3D window |
| **Moving body** | A Spherical Solid or Brick Solid block, joined to the world by a 6-DOF Joint so it can move freely | A rigid body with steel as its material, so Adams works out its mass and inertia |
| **Plate** | A Brick Solid held in place by a Rigid Transform | A box fixed to the ground with a Fixed joint |
| **Contact** | A Spatial Contact Force block (stiffness, damping, friction) | A solid-to-solid Contact: the IMPACT function for the normal force, plus friction coefficients for the slope |
| **Launch velocity** | "State Targets" on the 6-DOF Joint: vx = 2.50 m/s and vz = 4.33 m/s, at high priority | The initial velocity in the ball's properties |
| **Slope** | The plate is rotated inside the Rigid Transform, one run each at 17°, 20° and 22° | The plate sits on a revolute joint, and a motion tilts it up from flat; separate runs at each test angle gave the speed plots |
| **Output** | Joint sensor to a Scope, exported to Excel | Measures in the PostProcessor, exported to Excel |

## Results, as in our report

### 1  Drop onto a plate

![Simscape Multibody model of the drop test](images/ex1_simscape_model.png)

*Figure 2. The drop test in Simscape Multibody. The ball is joined to the World Frame by a 6-DOF Joint, so gravity alone moves it. The Base Plate is fixed through a Rigid Transform. The Spatial Contact Force block (dashed connections) keeps the ball from passing through the plate.*

![Adams View model of the drop test](images/ex1_adams_model.png)

*Figure 3. The same test in Adams View, with the ball above the dark plate and the contact marked CONTACT_1. The grey graduation cap is the Student Edition's watermark.*

![Ball height against time in both programs](images/ex1_overlay.png)

*Figure 4. Height of the ball's centre against time, both programs on one chart (our report's colours: Adams View orange, MATLAB blue). Both fall along the same curve and reach the plate after about 0.43 s. After that the ball stays on the plate: at 0.10 m in Adams, which is its radius, and at 0.15 m in Simscape.*

Both programs drop the ball along the same parabola, which shows that gravity, mass and the starting position were set up the same way. Our report concluded that the bounces also matched. Looking at the chart again, there are no bounces to compare: see [the check below](#drop-and-launch).

<details>
<summary>Each program's own plot and its 3D view at the end of the run</summary>

![Raw drop plots](images/ex1_raw_plots.png)

*Left: Simscape, exported to Excel; its sensor measured the position as a negative distance, so the curve runs from −1 to −0.15. Right: Adams View's PostProcessor.*

<p align="center">
  <img src="images/ex1_end_view_simscape.png" width="49%" alt="Simscape end view">
  <img src="images/ex1_end_view_adams.png" width="49%" alt="Adams end view">
</p>

*The ball at rest on the plate: Simscape's Mechanics Explorer (left) and Adams View (right), each in four views.*

</details>

### 2  Launch at an angle

![Simscape Multibody model of the launch test](images/ex2_simscape_model.png)

*Figure 5. The launch test in Simscape. It is the drop model with "State Targets" on the 6-DOF Joint, which start the ball at 2.50 m/s across and 4.33 m/s up. Two outputs from the joint, horizontal and vertical position, go to the Scope.*

![Adams View model of the launch test](images/ex2_adams_model.png)

*Figure 6. The launch test in Adams View. The ball starts at the left end of the plate, with the initial velocity set in its properties.*

![Ball height against time, launch test](images/ex2_overlay.png)

*Figure 7. Height of the ball's centre against time (MATLAB blue, Adams View red). The red curve almost hides the blue one: both rise to about 1.10 m after 0.44 s and land back on the plate after 0.88 s. The ball starts at 0.15 m because it starts resting on the plate.*

The two curves lie on top of each other, so the two ways of giving the ball its launch velocity (joint state targets in Simscape, an initial velocity in Adams) are equivalent. One correction to our report: its text says this chart shows height against horizontal distance, but it shows height against time. We never plotted the horizontal distance itself. The hand calculation gives a range of 2.21 m.

<details>
<summary>Each program's own plot and its 3D view at the end of the run</summary>

<p align="center">
  <img src="images/ex2_simscape_plot.png" width="49%" alt="Simscape scope plot">
  <img src="images/ex2_adams_plot.png" width="49%" alt="Adams PostProcessor plot">
</p>

*Height against time in Simscape's Scope (left) and Adams View's PostProcessor (right).*

<p align="center">
  <img src="images/ex2_end_view_simscape.png" width="49%" alt="Simscape end view">
  <img src="images/ex2_end_view_adams.png" width="49%" alt="Adams end view">
</p>

*The ball after landing: Simscape (left) and Adams View (right).*

</details>

### 3  Slide down a slope

Here we tested the two programs in different ways on purpose. In Simscape we fixed the plate at 17°, 20° and 22°, one run each, and watched whether the block moved. In Adams we tilted the plate slowly upwards to see at which angle the block breaks away, and also ran it at the three fixed angles.

![Simscape Multibody model of the slope test](images/ex3_simscape_model.png)

*Figure 8. The slope test in Simscape. The ball is replaced by a 0.1 m Sliding Cube. The plate's angle is set in the Rigid Transform block, and friction is switched on in the Spatial Contact Force block.*

![Adams View tilting run](images/ex3_adams_tilting.png)

*Figure 9. Adams View at the end of the tilting run (5 s). The plate pivots on a revolute joint, and a motion tilts it up from flat. The block (red) held still until the slope reached about 16° to 17°, then started to slide.*

<p align="center">
  <img src="images/ex3_17deg_overlay.png" width="32%" alt="Speed at 17 degrees">
  <img src="images/ex3_20deg_overlay.png" width="32%" alt="Speed at 20 degrees">
  <img src="images/ex3_22deg_overlay.png" width="32%" alt="Speed at 22 degrees">
</p>

*Figure 10. The block's speed against time at 17°, 20° and 22° (Adams View blue, MATLAB orange; click a chart to enlarge it). The block slides at all three angles, and the steeper the slope, the faster it goes. The Adams curve is always a little higher. At 22° the MATLAB curve goes flat after about 4.6 s.*

From these charts our report concluded that the block slides at every test angle, so the friction limit lies below 17°, and that Adams predicts slightly faster sliding than Simscape. The first conclusion is right. The second turns out to be mostly a matter of what was plotted.

<details>
<summary>Each program's own speed plots</summary>

<p align="center">
  <img src="images/ex3_17deg_simscape.png" width="49%" alt="Simscape 17 degrees">
  <img src="images/ex3_17deg_adams.png" width="49%" alt="Adams 17 degrees">
</p>

*17°: Simscape (left, exported to Excel) and Adams View (right). Both programs counted speed down the slope as negative.*

![20 degrees, both programs](images/ex3_20deg_plots.png)

*20°: Simscape (left) and Adams View (right).*

<p align="center">
  <img src="images/ex3_22deg_simscape.png" width="49%" alt="Simscape 22 degrees">
  <img src="images/ex3_22deg_adams.png" width="49%" alt="Adams 22 degrees">
</p>

*22°: Simscape (left), flat from about 4.6 s, and Adams View (right).*

</details>

## Checking against the hand calculation

*This section is my re-analysis, done after the project.*

Our report compared the two programs with each other. For this page I compared both with theory. The simulation files and exported data were not kept, so I read the curves back off the report's charts. A short script ([analysis/digitise_plots.py](analysis/digitise_plots.py)) finds each curve's colour in every pixel column and converts its position into a value, using two gridlines of known value on each axis. One pixel is about 3 mm on the height charts and between 0.001 and 0.016 m/s on the speed charts. The 377 points it read are in [data/digitised_curves.csv](data/digitised_curves.csv). [analysis/check_against_theory.py](analysis/check_against_theory.py) does the rest.

### Drop and launch

![Both programs against the hand calculation](figures/fall_and_projectile.svg)

*Figure 11. Height of the ball's centre read back off our charts (dots; Adams View blue, Simscape orange), against the hand calculation (black line). The dotted grey curve shows what a bounce would look like with a coefficient of restitution of 0.5. The gap in the Adams drop data around 0.8 s is where the Student Edition watermark hides the curve in Adams's own plot.*

| | Hand calculation | Adams View | Simscape |
|---|---|---|---|
| **Drop:** release height of the ball's centre | 1.00 m | 1.00 m | 0.99 m |
| Height where the ball comes to rest | | 0.10 m | 0.15 m |
| Fall before touching the plate | | 0.90 m | 0.85 m |
| Time to first contact, √(2h/g) with each model's own fall | | 0.429 s | 0.415 s |
| Gravity fitted to the falling part | 9.81 m/s² | 9.7 ± 0.2 m/s² | 9.8 ± 0.2 m/s² |
| Highest rise after the impact | 0.23 m if e = 0.5 | none | 0.01 m |
| **Launch:** gravity fitted to the flight | 9.81 m/s² | 9.85 m/s² | 9.80 m/s² |
| Vertical launch speed, fitted | 4.33 m/s | 4.36 m/s | 4.32 m/s |
| Time to the top | 0.441 s | 0.442 s | 0.440 s |
| Rise above the launch point | 0.956 m | 0.963 m | 0.951 m |
| Back at launch height | 0.883 s | 0.885 s | 0.881 s |
| Horizontal range | 2.21 m | not plotted | not plotted |

What this tells us:

- **Both programs fall and fly exactly as the hand calculation says**, within the 1 % or so that reading a chart allows. Gravity, mass and launch velocity were set up correctly in both.
- **Neither ball really bounces.** A steel ball dropped onto a thick steel plate bounces back a good part of the way. Even with a modest coefficient of restitution of 0.5, it would rise about 0.23 m. In Adams the ball sinks a few millimetres into the plate and stops dead; in Simscape it hops about 1 cm and stops. So the contact settings (stiffness and damping) absorbed almost all the energy of the impact in both programs. Our report says the bounces match in timing and height, but there were no bounces to compare, so restitution was never really tested.
- **The two drop models were not quite the same.** In both programs the ball's centre started 1.0 m up, but it came to rest at 0.10 m in Adams (its radius, so the plate's top face is at zero) and at 0.15 m in Simscape. The extra 0.05 m is half the plate's thickness, so the Simscape plate was most likely positioned by its centre rather than its top face. The Simscape ball therefore fell 0.85 m instead of 0.90 m and reached the plate 14 ms earlier. That is too small to see on the chart, but it is a difference between two models that were meant to be identical.

### Slope

A block on a slope starts to slide once the slope's pull, mg sin θ, beats the largest friction force the surface can give, μ mg cos θ, that is when tan θ > μ. With μ = 0.3 that happens at **θ = arctan 0.3 = 16.7°**. This fits the Adams tilting run (still at 16°, sliding just past 17°) and explains why the block slid at all three test angles. Once it slides, it accelerates at a = g (sin θ − μ cos θ).

![Accelerations and implied friction coefficients](figures/friction_check.svg)

*Figure 12. Left: the slope of each program's speed curve (a straight-line fit), against the hand calculation for the acceleration down the slope (solid line) and its horizontal part (dashed). Adams sits on the solid line and Simscape on the dashed one. Right: the friction coefficient each run implies. Read as horizontal speed, the three Simscape runs agree with each other and with the 0.3 we entered. Read as speed along the slope, they would need a friction coefficient that grows with the angle.*

| Angle | Hand calculation, along the slope | Its horizontal part (× cos θ) | Adams View | Simscape | Simscape ÷ Adams | cos θ |
|---|---|---|---|---|---|---|
| 17° | 0.054 m/s² | 0.051 m/s² | 0.054 m/s² | 0.057 m/s² | 1.07 | 0.96 |
| 20° | 0.590 m/s² | 0.554 m/s² | 0.589 m/s² | 0.564 m/s² | 0.96 | 0.94 |
| 22° | 0.946 m/s² | 0.877 m/s² | 0.947 m/s² | 0.891 m/s² | 0.94 | 0.93 |

Adams matches the hand calculation to within 0.2 % at every angle. Simscape is 4 to 6 % lower at 20° and 22°, which is the difference our report noticed. Three clues suggest that this is not a difference in physics but a difference in what was plotted:

1. **The ratio is close to cos θ.** At 20° and 22°, Simscape ÷ Adams is 0.96 and 0.94, close to cos θ (0.94 and 0.93). That is what you get when you compare the horizontal part of a speed with the full speed.
2. **Only the horizontal reading gives a consistent friction coefficient.** Working back from each slope, the Adams runs imply μ between 0.2999 and 0.3001. Read as horizontal speed, the Simscape runs imply 0.2983 to 0.2993 at all three angles. Read as speed along the slope, they would need μ to rise from 0.2996 to 0.3060 as the slope gets steeper, which a fixed friction coefficient cannot do (Figure 12, right).
3. **The flat end of the 22° curve.** The Simscape speed stops rising at 4.56 s and stays at 4.04 m/s. A block that slides off the end of the plate is in free flight, and in free flight only the horizontal part of its speed stays constant: its speed along the slope would rise even faster. On the horizontal reading, the block has slid 10.0 m when the curve goes flat, the full length of the plate (the hand calculation gives 4.59 s for a block starting at the top end).

So, compared like for like, both programs agree with the hand calculation. Adams is within 0.2 %. Simscape is within about 2 %: it slides slightly faster, as if μ were 0.298 instead of 0.300, and its curves are slightly jagged, which suggests that the contact force flickers a little as the block slides. At 17° the Simscape difference looks bigger, +12 %. That is only because 17° is so close to the slip angle: there, a 0.2 % change in friction changes the acceleration by 10 %.

I cannot prove this without the model files, which were not kept. Re-exporting Simscape's velocity along the plate's direction would settle it.

One more detail: at 17° the Adams curve jumps to about 0.06 m/s in the first tenth of a second and only then follows the expected slope. Contact friction in multibody programs is usually blended in over a small range of sliding speed (Simscape calls it the critical velocity, Adams the stiction transition velocity), so a block can slip a little before full friction takes hold. That is the most likely cause, but I did not check the Adams setting.

## Which one should you use?

At the end of the project we scored both programs on nine criteria, based on our experience with these three problems:

| Criterion | Adams View | Why | Simscape Multibody | Why |
|---|---|---|---|---|
| Accuracy | 5/5 | Industry-grade solver, stable and repeatable | 5/5 | Robust numerical solvers, validated physical libraries |
| Usability and interface | 4/5 | The CAD-like approach makes spatial modelling intuitive | 3/5 | Block diagrams are well organised, but 3D relationships are harder to picture |
| Contact mechanics | 5/5 | Dedicated IMPACT function; GSTIFF and WSTIFF handle stiff equations | 4/5 | Spatial Contact Force needs tuning; occasional numerical jitter |
| Control system integration | 3/5 | Little built-in control logic; needs external interfaces | 5/5 | Native Simulink integration: PID and state-space control are easy to add |
| Computational speed | 4/5 | Efficient solvers, reasonable run times | 4/5 | Adaptive variable-step solvers, comparable performance |
| 3D visualisation and geometry | 5/5 | Native 3D CAD environment | 3/5 | Basic 3D view; the focus is on signal flow |
| Friction and advanced contact | 5/5 | Static and dynamic friction in a dedicated formulation | 4/5 | Friction is modelled but needs parameter tuning |
| Mechatronics and system design | 5/5 | Mechanically focused; control needs separate tools | 5/5 | The whole system in one model: plant, controller, hardware-in-the-loop |
| Mechanical analysis and dynamics | 5/5 | Industry standard for suspensions, landing gear, engines | 4/5 | Capable, but less specialised for production validation |

Our recommendation:

- **For purely mechanical analysis, use Adams View.** Its contact handling, its solvers for stiff problems and its geometric interface make it the better tool when contact and kinematic precision matter most.
- **For mechatronics and control design, use Simscape Multibody.** When the mechanism has to work with a control algorithm, as in robotics or active suspension, having plant and controller in one Simulink model is a real advantage.

Looking back, two things about this table deserve a comment. The scores are our judgement after one project, not measurements: the two speed scores, for example, were never timed. And Adams's 5/5 for mechatronics contradicts its own justification; 3/5, the same as for control integration, would be consistent. It does not change the recommendation.

## How we ran the project

We ran the project over 16 weeks in a plan–do–check–act cycle. The first four weeks went to planning, learning the two programs and reading earlier comparisons. Weeks 4 to 11 were for modelling and benchmarking each problem in both programs, weeks 7 to 14 for checking, and weeks 12 to 16 for the report, the poster and the defence.

![Project charter](images/project_charter.png)

*Figure 13. Our project charter, from the A0 poster: subject, customer, problems to solve, conditions for success, and the actions in each phase.*

![Gantt chart](images/gantt_chart.png)

*Figure 14. Schedule, 15 October 2025 to 30 January 2026.*

![RACI matrix](images/raci_matrix.png)

*Figure 15. The planned split of tasks (R = responsible, A = approver, C = contributor, I = informed).*

## Differences from the report we handed in

| Our report | This page |
|---|---|
| The bounces match in timing and height | Neither model bounces, so restitution was not tested |
| The two drop models are identical | The ball fell 0.90 m in Adams and 0.85 m in Simscape before reaching the plate |
| The launch chart shows height against horizontal distance | It shows height against time; the 2.21 m range comes from the hand calculation |
| Adams predicts slightly faster sliding | Most likely the programs plotted different quantities; compared like for like, both match theory |
| Both programs agree with the analytical solutions | Right, but the report did not show the calculations. They are here now |
| Adams scores 5/5 for mechatronics | This contradicts its own justification; 3/5 would be consistent |

## How sure are we?

- **Chart reading.** One pixel is about 3 mm on the height charts and 0.001 to 0.016 m/s on the speed charts. The fitted slopes and launch values are good to about 1 %. The fitted gravity from the drop is good to about ±0.2 m/s², because the fall covers only a few pixel columns of a steep curve.
- **The horizontal-speed explanation is an inference.** It rests on three independent clues and fits all of them, but proving it would need the model files. One thing points the other way: in the screenshot of the Simscape model (Figure 8), the cube's 6-DOF Joint hangs from the tilted plate frame, and a joint normally reports position and velocity in that base frame, which would give the speed along the slope. But the Scope in that screenshot is not connected to any signal, so the curves we plotted must have come from a signal the screenshot does not show.
- **Contact settings.** The report did not record the stiffness and damping used in either program's contact model, so I cannot say exactly why the impacts were so heavily damped.

## If we ran it again

1. **Make the models truly identical.** Use the same origin in both programs (the plate's top face at zero) and the same release height. Plot the same quantity, the speed along the slope, and export the data as CSV files rather than charts.
2. **Test restitution properly.** Pick a target coefficient of restitution, say e = 0.8. Use Adams's restitution-based contact or tune its IMPACT stiffness and damping, tune Simscape's contact stiffness and damping to the same e, and compare the successive bounce heights with h_n = e^(2n) h₀.
3. **Test right around the slip angle.** Runs at 16.5°, 16.8° and 17° would show how each program's friction blending (critical velocity, stiction transition velocity) lets a block creep near the limit.
4. **Measure the speed claim.** Time each run, count solver steps, and use the same tolerances in both programs.
5. **Measure usability.** Time how long each model takes to build from scratch, and count the blocks or objects it needs.
6. **Keep the model files with the results.**

## Getting started with either program

Chapter 7 of our report is a step-by-step tutorial for beginners. In short:

**MATLAB with Simscape Multibody**
1. Create a MathWorks account with your university e-mail. Many universities have a campus-wide licence.
2. Run the installer and tick MATLAB, Simulink, Simscape and Simscape Multibody. Simscape alone does not include the 3D multibody blocks.
3. Type `simulink` in the Command Window, open a Blank Model, and add blocks from the Library Browser.
4. Set the solver in Model Settings (Ctrl+E) before you build. A variable-step solver such as ode45 is fine for smooth motion; use ode15s for stiff contact problems.
5. A first test model: a Sine Wave block into a Scope. Run it and open the Scope.

**Adams View**
1. Get the Student Edition. We downloaded ours from Hexagon's student portal, which no longer offers it now that Adams has moved to Cadence; ask your university's software service or check Cadence's site for the current version. Install Adams View, Adams Solver and the Adams PostProcessor.
2. Create a new model and choose its name, gravity and units, for example MMKS (mm, kg, N, s, degrees).
3. Build the parts from the Bodies tab, choose which body is the ground, and give the parts a material, so that their mass and inertia are right.
4. Add joints, contacts, forces and motions from the Connectors, Forces and Motions tabs.
5. Run a simulation, play the animation, and plot measures (positions, velocities, contact forces) in the PostProcessor.

## Reproduce my checks

```
python analysis/digitise_plots.py         # reads the curves off images/*.png  ->  data/digitised_curves.csv
python analysis/check_against_theory.py   # hand calculations and comparisons  ->  data/check_results.csv, figures/*.svg
```

Both scripts need Python 3 and nothing else.

## Files

```
├── README.md
├── analysis/
│   ├── digitise_plots.py         reads the report's charts back into numbers
│   └── check_against_theory.py   hand calculations, comparisons, figures 11 and 12
├── data/
│   ├── digitised_curves.csv      377 points read off the charts, with the chart each came from
│   └── check_results.csv         theory against both programs, quantity by quantity
├── figures/
│   ├── benchmark_cases.svg       figure 1
│   ├── fall_and_projectile.svg   figure 11
│   └── friction_check.svg        figure 12
└── images/                       screenshots and charts from our report
```

The screenshots and charts in `images/` come from our report, re-saved without metadata; the MATLAB and Adams logos we had pasted above some screenshots are cropped out. The Simulink and Adams model files are not included.

## References

1. MathWorks, *Simscape Multibody documentation*: [Spatial Contact Force block](https://www.mathworks.com/help/sm/ref/spatialcontactforce.html) (contact and friction law, critical velocity).
2. Cadence, [Adams Suite for Multibody Dynamics Simulation](https://www.cadence.com/en_US/home/resources/product-briefs/adams-pb.html), product brief. Adams came to Cadence with Hexagon's design and engineering business ([sale announced in September 2025](https://hexagon.com/about/news-media/press-releases/2388244/hexagon-agrees-sale-of-design-engineering-business-to-cadence-for-2-7bn-eur)).
3. MSC Software, *Adams Tutorial Kit for Mechanical Engineering Courses*, 3rd edition.
4. C. Chávez-Olivares, E. Rubio and C. Guzmán, "Study of dynamic simulators with ADAMS and Matlab/Simulink for control systems", *Revista Internacional de Métodos Numéricos para Cálculo y Diseño en Ingeniería*, 38(2), 2022. [doi:10.23967/j.rimni.2022.04.001](https://doi.org/10.23967/j.rimni.2022.04.001)
5. R. J. Pulles, [*Controller design for ADAMS models using Matlab/SIMULINK interaction*](https://pure.tue.nl/ws/files/4339937/614916.pdf), DCT report 2003.029, Eindhoven University of Technology, 2003.
6. K. Li, [*Multibody dynamic simulation with Simscape: methods and examples*](https://webthesis.biblio.polito.it/17488/), master's thesis, Politecnico di Torino, 2021.
7. F. P. Beer, E. R. Johnston and P. J. Cornwell, *Vector Mechanics for Engineers: Dynamics*, McGraw-Hill: projectile motion, dry friction and the coefficient of restitution.

---

*Team project by Nirav Prajapati, Ashikur Rahaman, Patrick Jones Rajabarlow and Dhiman Chandra Sarker, supervised by Mr Tarik Sadat at INSA Hauts-de-France. The section "Checking against the hand calculation", the figures 1, 11 and 12 and this write-up were added later by Ashikur Rahaman.*
