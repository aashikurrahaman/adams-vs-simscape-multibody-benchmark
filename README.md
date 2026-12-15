# A benchmark between Adams View and MATLAB Simscape Multibody

**Technical Note**

For action: Tarik SADAT  
Compiled by: PRAJAPATI, Nirav Prajapati · RAHAMAN, Ashikur · RAJABARLOW, Patrick Jones · SARKER, Dhiman Chandra  
Date: 30th January 2026

**Theme:** MITE 1 – Industrial Based Project

**Objective:** Publication of the results of homework project entitled: A benchmark between Adams View and MATLAB Simscape Multibody

## Summary – conclusion

In this project, we tried to make a benchmark between MSC Adams View and Matlab Simscape Multibody by modeling impact, friction, and projectile motion. We wanted to see how well each tool of these software handles these simulations. Both match up closely with theoretical results, so accuracy isn’t the issue. Their strengths just lie in different areas. Adams View stands out when it comes to detailed contact mechanics and showing geometry in depth. On the other hand, Simscape makes it easy to build models with block diagrams and plug in control systems without hassle. So the bottom line is : Adams works best for mechanical analysis, while Simscape is the top pick for mechatronic design.

## Abstract

Benchmarking is done on an individual basis: different sets of problems are used, and the procedures and conditions considered to measure computational efficiency are also different. In this scenario, it becomes almost impossible to compare the performance of the different available simulation methods objectively and quantitatively. To address this, this report directly compares two of the top Multibody Dynamics (MBD) simulation packages: MSC Adams View and MathWorks Simscape Multibody. The main objective is to evaluate the accuracy, usability, and computational efficiency of both environments when handling core mechanical problems.

Here’s what the study covers: three classic exercises. The first exercise simulates a steel ball dropping onto a steel plate, providing valuable insights into the modeling of impact dynamics and energy restitution. This scenario is particularly informative for understanding how each software handles sudden contact events and the subsequent force responses. The second exercise investigates a steel block sliding down an inclined plane, which serves as a classic testbed for analyzing frictional behavior and the accuracy of force predictions under constant acceleration. The third exercise involves the kinematic analysis of a projectile launched at a 60-degree angle, allowing for a direct assessment of each tool’s handling of non-linear motion, trajectory calculation, and time-dependent variables.

The results show what each tool does best. Each software solution brings its own set of unique advantages to the table. Adams stands out for its contact formulation, while Simscape’s block-diagram modeling makes system setup more intuitive. Based on these findings, we offer practical recommendations for using each tool in academic research and engineering projects.

## Ch.1 Introduction

**Context:** Multibody Dynamics (MBD) simulation has become the heart of modern mechanical engineering. When it comes to building and simulating complex mechanical systems, ADAMS stands out. It handles geometric visualization well and comes packed with powerful mechanical solvers. But here’s the catch: ADAMS doesn’t make it easy to analyze dynamic behavior or design controllers for these systems. That’s where Matlab/Simulink comes in. With its wide range of built-in control strategies and analysis tools covering both linear and nonlinear cases it simplifies these tasks a lot.

**Software Overview & Industrial Relevance :**

**MSC Adams View :**

- Adams (Automatic Dynamic Analysis of Mechanical Systems) stands out as the gold standard for multibody dynamics. It runs on a maximal coordinate system and brings in specialized solvers like GSTIFF and WSTIFF, both built to tackle stiff differential-algebraic equations (DAEs). The interface feels familiar if you’ve used standard CAD software it’s very much centered around geometry.
- It is important to note here that GSTIFF (Gear Stiff) and WSTIFF (Wielenga Stiff) are the specific numerical integration algorithms (solvers) used by MSC Adams to calculate the behavior of mechanical systems over time.
- In industry, Adams really proves its worth. Automotive and aerospace engineers rely on it for everything from vehicle suspension kinematics and ride and handling studies to landing gear dynamics and engine mechanism analysis. Adams isn’t just about crunching numbers; it’s about accuracy. The software handles tough contact problems and flexible bodies with ease, making it essential for high-fidelity virtual prototyping. Companies count on Adams to deliver the physical accuracy they need to cut down on expensive physical tests.

**Matlab Simscape Multibody :**

- Simscape Multibody, which used to be called SimMechanics, gives you a way to simulate 3D mechanical systems right inside Simulink. It’s not like Adams view here, you build your models by dragging and connecting blocks that stand in for bodies, joints, and forces. The software pulls everything together, sets up the equations of motion for your whole system.
- The system sets up the full equations of motion, then passes them straight to MATLAB’s built-in ODE solvers like ode45 or ode15s. Where Ode45 (based on the Runge-Kutta (4,5) formula) is the standard solver for non-stiff problems, offering a good balance of accuracy and speed for smooth motion. ode15s, on the other hand, is a variable-order solver specifically designed for stiff systems such as those involving high-speed collisions or stiff springs. This solver adapts its order on the fly and tackles stiff systems head-on, much like GSTIFF in Adams view software.
- In real-world engineering, Simscape leads the way in robotics, mechatronics, and control system design. Its deep integration with Simulink makes it the top pick for engineers building control logic like PID controllers for robotic arms right alongside the physical model. Everything comes together in one place with Model-Based Design, so you can simulate both the mechanical system and the electronic control unit (ECU) in a single, unified environment.

**Problem Statement & Motivation:** This assignment aims to set a benchmark between two software tools by evaluating them directly against each other. The process begins with capturing real-world motion and user interactions, which are then input into each software to observe how effectively they can simulate and visually represent these events. By conducting this hands-on examination, we gain valuable insights into the strengths and weaknesses of each tool. The primary objectives are to assess which software offers a more intuitive and user-friendly experience, delivers more accurate results in replicating real-world scenarios, and processes information more efficiently in terms of speed.

These factors are not only essential for users seeking reliable and quick solutions, but are also critical for both students who are learning about simulation technologies and engineers who depend on precision and efficiency in their professional work. Ultimately, this comparison will highlight practical differences that might influence the choice of software in educational or industrial contexts, ensuring that users can make well-informed decisions based on both performance and usability.

## Ch.2 Objective

The main objective of this report is to identify:

- How do MSC Adams View and MATLAB Simscape Multibody compare in terms of usability for modeling and simulating multibody dynamic systems?
- How consistent and accurate are the simulation results produced by both tools when applied to the same mechanical system?

To address these questions,this report sets up a head-to-head comparison between MSC Adams View and MATLAB Simscape Multibody. We built the three same multibody systems in both, then compared how each one handled the dynamics looking at both the graphs and the numbers that came out as the result of simulation. We dug into three big areas : how easy it is to use each tool (from setting up models to learning the software), how close their results match for kinematics and dynamics, and how efficient they are in terms of simulation speed and reliability.

In the end, we want to give upcoming students and professional engineers some real, practical advice to help them pick the right tool for their multibody dynamics work in their career and some tutorials to learn these two softwares.

## Ch.3 Project Planning

To ensure a structured and efficient workflow, the project planning phase was organized around specific tasks, critical deadlines, and milestones. This approach ensured the project remained on its intended trajectory and that all targets were met according to the schedule.

### 3.1 Project Schedule (Gantt Chart)

The project schedule was established using a Gantt chart, the timeline was divided into four key phases, Following the PDCA (Plan-Do-Check-Act) cycle.

![Figure-1. Gantt chart](images/gantt_chart.png)

*Figure-1. Gantt chart*

### 3.2 Roles and Responsibilities (RACI Matrix)

To clarify team responsibilities and ensure accountability, a RACI matrix was utilized. This tool assigned who was Responsible, Approver, Contributor, and involved for each task.

With this structure, everyone understood their duties, communication channels, and how their work contributed to the project’s overall progress

![Figure-2. RACI Matrix](images/raci_matrix.png)

*Figure-2. RACI Matrix*

## Ch.4 Methodology & Modelling

For each exercise, we began by constructing detailed models of the system in both MSC Adams View and MATLAB Simscape Multibody, carefully ensuring that all physical parameters such as mass, geometry, joint constraints, and material properties were identical across both platforms

### 4.1 Free Fall & Impact (Restitution)

- This exercise explores how a steel sphere behaves as it drops from a set height (1 meter) and hits a solid steel plate.
- To ensure a fair comparison, both simulations used the exact same parameters.  
  **Material :** Steel,  
  **Density (ρ) :** 7850 kg/m³  
  **Gravity :** 9.81 m/s²  
  **Ball Radius :** 0.1 m

**For MATLAB Simscape Multibody:**

![Figure-3](images/ex1_simscape_model.png)

*Figure-3. MATLAB Simscape Multibody arrangement for the free-falling ball*

- Based on the Figure-3, we can see how this Simulink model, built with Simscape Multibody, handles a free-falling ball scenario:
- **Environment Setup:** The setup starts with the basics. We’ve got a World Frame that locks in our global coordinate system. Gravity pulls straight down the Z-axis at -9.81 m/s², and Solver and Mechanism Configuration blocks take care of the simulation’s nuts and bolts.
- **The Falling Object (Ball):** A spherical solid block labeled "Ball" represents the moving object and is connected to the world frame with the help of a 6-DOF Joint (Six Degrees of Freedom). That joint gives the ball total freedom of six degrees of movement so gravity can do its thing, and the ball falls naturally.
- **The Ground (Base Plate):** A fixed rectangular solid labeled "Base Plate" serves as the ground. It is rigidly connected to the world frame, ensuring it remains stationary during the simulation.
- **Collision Physics:** A Spatial Contact Force block connects the geometry of the "Ball" and the "Base Plate" (indicated by the dashed lines). The block calculates contact forces between the ball and the plate, stopping the ball from passing through and letting it bounce, depending on how we set the values of stiffness and damping.
- **Data Visualization:** A PS-Simulink Converter and Scope are connected to the system (likely reading position data from the joint) to visualize the trajectory and impact of the ball over time.

**For MSC Adams View :**

![Figure-4](images/ex1_adams_model.png)

*Figure-4. MSC Adams View setup for the free-falling ball*

- Based on Figure-4, we can see how the Adams View environment handles the same physical scenario :
- **Model Construction :** We built the geometry directly in the 3D workspace. The "Base Plate" is locked to the ground background using a Fixed Joint, while the "Ball" is created as a rigid body positioned at the 1-meter height, leaving it free to move.
- **Material Properties :** Just to match with MATLAB, we define new material with the density 7850 kg/m³ for both the ball and the plate. This allows Adams to automatically compute the correct mass and inertia properties based on the geometry.
- **Collision Physics:** We applied a Contact Force (Solid-to-Solid) between the ball and the plate. The Impact function takes care of calculating restitution and damping forces when the two collide.
- **Data Visualization:** To capture the data, we set up a Measure on the ball’s center of mass. This tracks its vertical position over time, so we get a clear trajectory curve.
- That data lets us compare these results directly with what we see from Simscape.

**Simulation Results & Comparison :**

- We ran both simulations for the same duration and plotted the vertical displacement of the ball’s center of mass over time (ball’s position over time).
- The graphs below are the results from MATLAB Simscape Multibody and MSC Adams View.

![Figure-5](images/ex1_raw_plots.png)

*Figure-5. Vertical displacement vs. Time in MATLAB (Left) and MSC Adams View (Right).*

- The graph below overlays the results from MATLAB Simscape Multibody against the benchmark data from MSC Adams View

![Figure-6](images/ex1_overlay.png)

*Figure-6. Comparison of vertical displacement vs. Time (Simscape vs. Adams View)*

**Analysis of Results :**

- **Trajectory Agreement :** Figure-6 tells the story pretty clearly. The curves from both software packages line up almost perfectly. Both simulations show that classic parabolic drop confirming that the gravitational acceleration (9.81 m/s²) is correctly defined in both environments.
- **Impact Verification :** The timing of the bounces matches up, and the ball reaches the same max height after every bounce. That means the contact parameters stiffness, damping, and restitution carried over smoothly from Adams’ “Impact” function to Simscape’s “Spatial Contact Force” block.

<p align="center">
  <img src="images/ex1_end_view_simscape.png" width="49%" alt="Figure-7, MATLAB">
  <img src="images/ex1_end_view_adams.png" width="49%" alt="Figure-7, MSC Adams View">
</p>

*Figure-7. Visual confirmation of the impact in MATLAB (Left) and MSC Adams View (Right).*

- **Conclusion:** The tiny differences between the two datasets prove that our Simscape Multibody model is accurate. It shows that the block-diagram approach in MATLAB yields physically equivalent results to the geometric modeling approach in MSC Adams.

### 4.2 Projectile Motion

- This exercise analyzes the kinematic behavior of the sphere when launched with an initial velocity at a specific angle, to see if the software really handles two-dimensional motion vectors the way it should.
- To ensure a fair comparison, both simulations used the exact same initial conditions :  
  **Launch Angle (θ):** 60° from horizontal direction  
  **Initial Velocity (v₀) :** 5 m/s
- The goal is simple to figure out how far the sphere travels horizontally (the range) and how fast it’s moving when it hits the ground.

**For MATLAB Simscape Multibody:**

![Figure-8](images/ex2_simscape_model.png)

*Figure-8. Simscape Multibody arrangement for Projectile Motion.*

- Based on Figure-8, the setup remains similar to the free-fall experiment but with a critical modification to the 6-DOF Joint to introduce the launch vector and add more :
- **State Targets :** To simulate the launch, we modified the 6-DOF Joint parameters. Instead of starting from rest, we enabled the "State Targets" option within the 6-DOF Joint block and we calculated velocity components using trigonometry because the 6-DOF Joint block in Simscape defines motion using the Cartesian Coordinate System (X, Y, Z). So the…

  Velocity (x) = 5 x cos (60) = 2.50 m/s  
  Velocity (z) = 5 x sin (60) = 4.33 m/s

- **Priority Configuration :** These velocity targets were set to "High Priority" to force the solver to begin the simulation with exactly these kinematic conditions.
- **Sensing:** We added an output to the Joint Sensor to track position on the X-axis (Range) in addition to the Z-axis (Height).

**For MSC Adams View:**

![Figure-9](images/ex2_adams_model.png)

*Figure-9. MSC Adams View setup for Projectile Motion*

Based on Figure-9, we configured the projectile motion by directly modifying the rigid body properties of the "Ball".

**Simulation Results & Comparison :**

The graph below are the results from MATLAB Simscape Multibody and MSC Adams View.

<p align="center">
  <img src="images/ex2_simscape_plot.png" width="49%" alt="Figure-10, MATLAB">
  <img src="images/ex2_adams_plot.png" width="49%" alt="Figure-10, MSC Adams View">
</p>

*Figure-10. Graph of Position vs Time in MATLAB (Left) and MSC Adams View (Right).*

The graph below overlays the results from MATLAB Simscape Multibody against the benchmark data from MSC Adams View.

![Figure-11](images/ex2_overlay.png)

*Figure-11. Trajectory Comparison (Simscape vs. Adams View)*

**Analysis of Results :**

- We plotted the vertical position (Z) against the horizontal position (X) to visualize the projectile's physical path through the air.
- **Trajectory Analysis:** As shown in Figure-11, both softwares provide an identical parabolic arc. The ball reaches the same max. height and lands at the same X-distance (Range), confirming that the velocity vector decomposition was handled correctly in both tools.
- **Impact Verification :** The total horizontal distance the "Range" matches in both platforms. When the ball hits the plate at an angle, the simulations show the same rebound pattern.

<p align="center">
  <img src="images/ex2_end_view_simscape.png" width="49%" alt="Figure-12, MATLAB">
  <img src="images/ex2_end_view_adams.png" width="49%" alt="Figure-12, MSC Adams View">
</p>

*Figure-12. Visual confirmation of the impact in MATLAB (Left) and MSC Adams View (Right).*

- **Conclusion :** These matching results confirm the Simscape Multibody model gets 2D kinematics right. Setting "State Targets" in the 6-DOF Joint block is physically equivalent to defining rigid body initial velocities in MSC Adams. Both approaches predict projectile motion accurately.

### 4.3 Friction & Inclined Plane Test (Static vs. Dynamic)

- In this final exercise, we investigated the static friction limit (the "Angle of Repose"). The goal was to determine the precise angle at which a block resting on a surface begins to slip due to gravity overcoming static friction.
- **Methodological Comparison :** Unlike the previous exercises where the setup was identical, here we used two different testing approaches to validate the same physical property:  
  **In MATLAB :** A **"Static"** approach (Discrete testing at fixed angles 17°, 20° and 22°.  
  **In Adams view :** A **"Dynamic"** approach (slowly tilting the base from 0° up to 22°).
- To ensure a fair comparison, both simulations used the exact same parameters…  
  **Material :** Steel,  
  **Density (ρ) :** 7850 kg/m³  
  **Base plate :** 10.0 x 1.0 x 0.1 m  
  **Sliding Cube :** 0.1 x 0.1 x 0.1 m  
  **Friction** (Static & Dynamic) : 0.3

**For MATLAB Simscape Multibody :**

![Figure-13](images/ex3_simscape_model.png)

*Figure-13. Simscape Multibody arrangement for the Static Inclined Plane test*

- Figure 13 shows the Simscape Multibody setup we used for the Static Inclined Plane test. Here’s how we adapted the block diagram for these static experiments:
- **Geometry Replacement:** We swapped the previous "Ball" component for a "Sliding Cube", a solid block (measuring 0.1 x 0.1 x 0.1 meters). The 6-DOF Joint connects this cube to the World Frame, so the cube can move freely as long as the forces let it.
- **Setting the Incline (Static Angle):** To set the incline, we didn’t use any dynamic tilting as you’d find in Adams. Instead, we used a Rigid Transform block attached to the “Base Plate.” For each test, we manually adjusted the Rotation parameter in this block by 17°, 20°, or 22° around the Z-axis to create a fixed slope.
- **Contact & Friction:** A Spatial Contact Force block connects the “Sliding Cube” to the “Base Plate.” And also, we turned on the ‘friction’ setting in this block and entered the static coefficient (μs), so the simulation accurately models the resistive force against gravity.
- **Pass/Fail Detection:** A Scope is connected to the joint's sensor to monitor position. This allows us to visually verify if the block remains at 0 velocity (Static Equilibrium) or accelerates down the slope (Sliding) for each specific angle.

**For MSC Adams View :**

![Figure-14](images/ex3_adams_tilting.png)

*Figure-14. Dynamic tilting simulation in MSC Adams View.*

Based on Figure-14, we set up a dynamic experiment to find the exact slipping point.

**Mechanism :** We fixed the Base Plate to the ground using a Revolute Joint, then applied a rotational motion driver to slowly tilt the plate from horizontal (0°) upwards.

**Visual Observation :** As the simulation played, the block remained "stuck" to the surface as it tilted. Precisely when the inclination passed 17° the block broke static equilibrium and began sliding on the base plate.

1. **At 17° :** In Figure-15, the graphs below are the results of Velocity vs Time at 17° from MATLAB Simscape Multibody and MSC Adams View.

<p align="center">
  <img src="images/ex3_17deg_simscape.png" width="49%" alt="Figure-15, MATLAB">
  <img src="images/ex3_17deg_adams.png" width="49%" alt="Figure-15, MSC Adams View">
</p>

*Figure-15 : Graph of Velocity vs Time (17°) in MATLAB (Left) and MSC Adams View (Right).*

Figure-16, the graph below overlays the results from MATLAB Simscape Multibody against the benchmark

![Figure-16](images/ex3_17deg_overlay.png)

*Figure-16. Trajectory Comparison (MATLAB vs. Adams View)*

2. **At 20° :** In Figure-17, the graphs below are the results of Velocity vs Time in 20° from MATLAB Simscape Multibody and MSC Adams View

![Figure-17](images/ex3_20deg_plots.png)

*Figure-17: Graph of Velocity vs Time (20°) in MATLAB (Left) and MSC Adams View (Right)*

In Figure- 18, the graph below overlays the results from MATLAB Simscape Multibody against the benchmark data from MSC Adams View:

![Figure-18](images/ex3_20deg_overlay.png)

*Figure-18. Trajectory Comparison (MATLAB vs. Adams View)*

3. **At 22° :** In Figure- 19, the graphs below are the results of Velocity vs Time in 22° from MATLAB Simscape Multibody and MSC Adams View.

<p align="center">
  <img src="images/ex3_22deg_simscape.png" width="49%" alt="Figure-19, MATLAB">
  <img src="images/ex3_22deg_adams.png" width="49%" alt="Figure-19, MSC Adams View">
</p>

*Figure-19 : Graph of Velocity vs Time (22°) in MATLAB (Left) and MSC Adams View (Right)*

In Figure- 20, the graph below overlays the results from MATLAB Simscape Multibody against the benchmark data from MSC Adams View.

![Figure-20](images/ex3_22deg_overlay.png)

*Figure-20. Trajectory Comparison (MATLAB vs. Adams View)*

**Analysis of Results :**

**Finding the Slipping Point :** We tested the block at angles of 17°, 20°, and 22°. In every case, the block immediately started to slide down. This confirms that the friction "limit" is definitely lower than 17°. This matches our earlier test where we found the block stays still until it reaches 16°.

**Comparing the Software (Adams vs. MATLAB) :** Both programs correctly showed that as the ramp gets steeper, the block slides faster. However, there was a small difference in the results: **Adams View :** Predicted that the block would slide slightly faster and further. **MATLAB :** Predicted slightly slower movement compared to Adams.

## Ch. 5 Benchmark

### 5.1 MATLAB Simscape Multibody

**Pros :**

- Integrated directly with MATLAB/Simulink, ideal for mechatronics, robotics, and control co‑design.
- Block-diagram modeling makes system structure and signal flow easy to understand and modify.
- Reuses robust MATLAB ODE solvers (ode45, ode15s), giving accurate results for both smooth and stiff systems.
- Good ecosystem for multi‑physics modeling (can combine with other Simscape domains such as electrical or thermal).

**Cons :**

- 3D geometric visualization is less detailed and less CAD‑like than Adams, so complex mechanisms are harder to inspect visually.
- Contact and friction models may require more parameter tuning to avoid numerical noise compared with Adams’ IMPACT formulation.
- For very large, purely mechanical assemblies, Adams is often preferred by industry as the more specialized tool

### 5.2 ADAMS VIEW

**Pros :**

- Very strong for detailed mechanical analysis, especially contact, friction, and flexible bodies.
- CAD-like 3D interface makes geometry creation and visualization intuitive for mechanical engineers.
- Specialized stiff solvers (GSTIFF, WSTIFF) handle difficult impact and DAE problems robustly.
- Widely adopted in automotive and aerospace for suspension, landing gear, and mechanism studies (high industrial credibility).

**Cons :**

- Limited native support for control-system design and co‑simulation with ECUs; needs external tools.
- The learning curve can be steep for students unfamiliar with CAE workflows and solver settings.
- Less convenient for integrated multi‑domain or mechatronic models (mechanics + electronics + control).

### Trade-off Matrix

Major necessity for a multibody dynamics software has been categorized and evaluated based on project usage experience with justifications.

| Evaluation Category | Adams Score | Adams Justification | MATLAB Score | MATLAB Justification |
|---|:---:|---|:---:|---|
| 1. Accuracy | 5/5 | Proven, industry‑grade multibody solver that delivers stable and repeatable results for complex mechanical systems | 5/5 | Accurate multi‑domain simulations built on robust numerical solvers and validated physical libraries |
| 2. Usability & Interface | 4/5 | CAD-like geometric approach intuitive for spatial modeling | 3/5 | Block-diagram logic organized but less intuitive for 3D spatial relationships |
| 3. Contact Mechanics | 5/5 | IMPACT function specialized; GSTIFF/WSTIFF solvers handle stiff DAEs | 4/5 | Spatial Contact Force requires tuning; occasional numerical jitter |
| 4. Control System Integration | 3/5 | Limited built-in control logic; requires external interfaces | 5/5 | Native Simulink integration; seamless PID, state-space control |
| 5. Computational Speed | 4/5 | Efficient solvers; reasonable simulation time | 4/5 | Variable-step ODE solvers adaptive; comparable performance |
| 6. 3D Visualization & Geometry | 5/5 | Native 3D CAD environment; real-time rendering | 3/5 | Basic 3D visualization; focuses on signal flow |
| 7. Friction & Advanced Contact | 5/5 | Static/dynamic friction handled by specialized formulation | 4/5 | Friction modeled but requires parameter tuning |
| 8. Mechatronics & System Design | 5/5 | Mechanical focused; requires separate tools for control | 5/5 | Full system modeling: plant + controllers + hardware-in-loop |
| 9. Mechanical Analysis & Dynamics | 5/5 | Industry standard for suspension, landing gear, engine | 4/5 | Capable but less specialized for production validation |

## Ch. 6 Conclusion

The comparative analysis of MSC Adams View and MathWorks Simscape Multibody across three fundamental exercises impact dynamics, friction dynamics, and projectile motion has revealed distinct advantages and limitations for each platform.

- **Accuracy :** Both tools demonstrated high accuracy when benchmarked against theoretical analytical solutions. In the Projectile Motion exercise, both solvers produced trajectories nearly identical to the theoretical parabola. However, in Impact Dynamics, Adams View's default `IMPACT` function provided slightly more stable contact force results compared to Simscape's `Spatial Contact Force`, which required careful tuning of stiffness and damping parameters to avoid numerical jitter.
- **Usability & Workflow:** Adams View excels in geometric visualization and contact setup. The CAD-like interface allows for intuitive definition of 3D geometry and contact pairs (e.g., Sphere-to-Plane). Conversely, Simscape Multibody relies on a block-diagram approach, which, while less intuitive for visualizing 3D spatial relationships initially, offers superior organization for system logic and signal flow.
- **Recommendations:** **For Pure Mechanical Analysis:** MSC Adams View is recommended. Its robust solvers (GSTIFF/WSTIFF) and intuitive geometric interface make it the superior choice for complex mechanical assemblies where contact mechanics and kinematic precision are the primary concerns. **For Mechatronics & Control Design :** MathWorks Simscape Multibody is recommended. Its seamless integration with Simulink makes it ideal for projects where the mechanical plant must interact with complex control algorithms (e.g., robotics, active suspension), allowing for unified Model-Based Design.

In summary, while both software packages are capable of solving standard multibody dynamics problems, the choice between them should be driven by the specific engineering context: Adams for high-fidelity mechanical verification, and Simscape for system-level design and control integration.

## Ch. 7 Tutorial

### 7.1 Tutorial for MATLAB

Here is a step-by-step tutorial for getting started with MATLAB, specifically focused on setting you up for modeling work (typically done using the Simulink extension).

**Phase 1 : Installation and Setup:** Before you can model, you need to ensure you have the right "toolboxes" installed. MATLAB is the base language, but Simulink and Simscape are the engines used for physical modeling.

**1. Create a MathWorks Account:** Go to the MathWorks website and create an account using your email (For our university you can direcly go to website - https://fr.mathworks.com/academia/tah-portal/universite-polytechnique-hauts-de-france-31159100.html)

**Creating a MATLAB account :**

- Create a MathWorks account using your university email address: http://mathworks.com/account
- Enter the requested information on this page to get validation E-mail :
- When you create your account, a validation email is sent to our university Email address.
- After validating the address and when prompted, enter the provided activation key (see top of page).
- Go to the following page: http://mathworks.com/downloads/web_downloads/select_release

**2. Download the Installer :** Log in and download the installer for your operating system (Windows, Mac, or Linux).

**3. Run the Installer:** Launch the executable. You will be asked to log in again to verify your license.

**4. Select Products (Crucial Step) :** You will see a long list of products. Do not just click "Next." For modelling, you must check the following:

- MATLAB (Required)
- Simulink (Required for block-diagram modeling)
- Simscape (Required for physical systems like mechanics or fluids).

**5. Finish Installation :** Click "Install" and wait. This can take some time as the software is large.

- For any help regarding MATLAB, you can go through this web page : https://fr.mathworks.com/help/install/install-products.html

![Figure-21](images/fig21_matlab_help.png)

*Figure-21. MATLAB help page*

**Phase 2: The MATLAB Interface :** Once installed, open MATLAB. The interface can be intimidating, but you only need to focus on three main areas to start.

- The Command Window (Center): This is where you type direct commands (like a calculator) or launch tools.
- 2. The Current Folder : This shows your files. Tip: Always create a specific folder for your project on your computer and navigate to it here before you start working.
- 3. The Workspace (Left): This stores your variables. If you define mass = 5 in the command window, it will appear here.

![Figure-22](images/fig22_matlab_interface.png)

*Figure-22. The MATLAB Interface*

**Phase 3: Launching the Modeling Environment (Simulink) :** While you can write code in MATLAB, "modeling" usually happens in Simulink.

1. **Open Simulink:** In the MATLAB "Home" tab, look for the Simulink button, or simply type simulink in the Command Window and press Enter. (See Figure. -22)
2. **Create a Blank Model:** On the Simulink Start Page, click "Blank Model." This opens a white canvas where you will build your system. (See Figure. -22)
3. **Open the Library Browser:** In the new model window, click the Library Browser icon (looks like four squares) in the toolbar. This contains all the blocks you will use (e.g., Integrators, Scopes).

![Figure-23](images/fig23_simulink_location.png)

*Figure-23. Simulink location in MATLAB INTERFACE*

![Figure-24](images/fig24_simulink_interface.png)

*Figure-24. The MATLAB Simulink Interface*

**Phase 4: Preparing Your Model Settings :** Before dragging and dropping blocks, you should configure the "solver." This tells MATLAB how to calculate the math behind your model.

1. **Open Model Settings :** Press Ctrl + E (or go to the Modeling tab > Model Settings).

![Figure-25](images/fig25_configuration_parameters.png)

*Figure-25. Configuration parameter Window*

2. **Select Solver Type :**
   - **Variable-step:** Good for general simulation (default).
   - **Fixed-step:** Required if you are simulating for real-time hardware or need precise time steps (common in engineering benchmarks).
3. **Set Stop Time :** Determine how long the simulation should run (e.g., 10.0 seconds).

**Phase 5 : Building a Simple Test Model :** To ensure everything is working…

- From the Library Browser, find Sources and drag a Sine Wave block onto your canvas.

![Figure-26](images/fig26_library_browser.png)

*Figure-26. Simulink Workspace Window*

- Find Sinks and drag a Scope block onto the canvas.
- Connect the output arrow of the Sine Wave to the input arrow of the Scope.

![Figure-27](images/fig27_workspace.png)

*Figure-27. Simulink Workspace Window*

- Click the green Run button at the top.
- Double-click the Scope block to see the generated wave.

![Figure-28](images/fig28_sine_output.png)

![Figure-28, scope](images/fig28_scope.png)

*Figure-28. Simulation output showing the generated sine wave signal.*

This concludes the basic setup for the Simulink model.

### 7.2 Tutorial for MSC Adams View

Here is a step-by-step tutorial for getting started with MSC Adams (Adams View) :

**Phase 1 : Installation and Setup:** Unlike MATLAB, Adams is part of the Hexagon (formerly MSC Software) suite. You need to ensure you have the "View" module active.

1. **Create an MSC Account:** Go to the Hexagon/MSC Software academic portal and create an account using your university email, and enter your details to wait for the download link from Adams View. https://hexagon.com/products/product-groups/computer-aided-engineering-software/adams
2. **Download the Installer :** Look for "Adams Student Edition" or the standard "MSC Adams" installer provided by your institution.
3. **Run the Installer:** Launch the executable.
4. **Select Products:** When prompted to select modules, ensure the following are checked:
   - Adams View (The core interface for building models).
   - Adams Solver (The engine that calculates the physics).
   - Adams PostProcessor (Required for plotting graphs and analyzing results).
5. **Finish Installation :** Click "Install." Note that you may need to point the installer to your university’s License Server.

**Phase 2: The Adams View Interface:** Once installed, open Adams View. The interface is more graphical than MATLAB.

1. **Title bar** – The very top Windows bar showing “Adams View Adams 2025.1 SE” and the standard window buttons.
2. **Menu bar** – The text menu directly under the title bar (File, Edit, View, Settings, Tools).
3. **Ribbon (tool ribbon)** – The band of tabbed tool panels (Bodies, Connectors, Motions, Forces, Elements, Design Exploration, Plugins, Machinery, Simulation, Results) with icon groups such as Solids, Flexible Bodies, Construction, Booleans, Features.
4. **Model Browser** – The left-side panel with MODEL_1 and the folders Bodies, Forces, Materials and the tabs Browse, Groups, Filters.
5. **Graphics / Modeling window** – The large central blue area where the model and grid are displayed (your graduation-cap sketch and gravity marker).
6. **View triad** – The small XYZ axis symbol at the lower-left corner of the graphics window that indicates the global coordinate directions.
7. **Search box / Command box** – The small text box labeled “Search” at the bottom of the Model Browser for finding database objects.
8. **Message / Prompt area** – The narrow strip just above the Windows taskbar that shows prompts such as “Select; Clear the select list.”
9. **Status toolbar / View controls** – The row of small buttons and indicators at the lower-right (view controls, play/stop, grid, and icon toggles).

![Figure-29](images/fig29_adams_interface.png)

*Figure-29. The Adams View Interface*

**Phase 3: Preparing Your Model Environment:** Compared with MATLAB, Adams/View offers a more intuitive, model‑focused environment for building mechanisms and systems. Instead of writing extensive code, you mainly work through graphical tools and a consistent sequence of operations, which makes learning and using the software more approachable for beginners.

For any model in Adams View, you typically follow a few common steps.

**Step 1: Create a New Adams database**

- Click on Create a New Model.
- For the Model name, change it to the name of your model (e.g., Model_1)
- For the Gravity, choose Earth Normal (-Global Y).
- For the Units, set it to MMKS - mm,kg,N,s,deg. (or MKS if you work with meter units instead of millimeters)
- From the Working Directory, select the Drive Location where you want to save your data/file
- Then click OK.

<p align="center">
  <img src="images/fig30_setup_a.png" width="49%" alt="Figure-30">
  <img src="images/fig30_setup_b.png" width="49%" alt="Figure-30">
</p>

*Figure-30. Basic Set-up for Adams View*

**Step 2: Model the Parts (Bodies)**

Once the database is created, the next task is to build the physical components of your system. Use the tools in the Bodies ribbon (or import CAD geometry) to define each part of the mechanism.

- Create the main rigid bodies that represent your system (for example, ball, block, ramp, plate, ground support).
- Choose appropriate solid shapes (box, cylinder, sphere, extrusion) or import existing geometry, then scale them to match your intended dimensions.
- Position each body in the graphics window so that the initial layout matches the physical situation you want to study.
- Define which body will act as ground (fixed reference) and keep all other parts as moving bodies.
- Assign material or density values when mass and inertia must be realistic for your simulation.

![Figure-31](images/fig31_parts.png)

*Figure-31. The Adams View Parts Modelling*

**Step 3: Define Connections, Forces, Loads, and Design Variables**

After creating the parts, the next step is to describe how they interact and how the model will be driven.

- Add joints and constraints (for example, revolute, translational, fixed) between bodies and ground so each part moves only in the allowed directions.
- Create contact definitions where bodies touch (ball–ramp, ball–plate, block–plane) and specify basic stiffness, damping, and friction values.
- Apply key forces or motions such as gravity overrides, actuators, springs, or prescribed joint motions when needed.
- Introduce simple design variables (for example, ramp angle, initial height, or stiffness) if you want to study how changing these parameters affects the model’s behavior.

![Figure-32](images/fig32_connections.png)

*Figure-32. The Adams View: Define Connections, Forces, Loads, and Design Variables*

**Step 4: Run the Simulation and View Results**

After the connections and loads are defined, you can simulate the motion and see how the model behaves.

- Set the simulation type to a standard dynamic run and choose a suitable end time and number of steps so the motion is captured smoothly.
- Click the run/simulation button to calculate the motion, then play the animation in the graphics window to visually check that everything behaves as expected.
- Use plots or measures (for example, displacement, velocity, acceleration, or contact force) to extract key numerical results and, if necessary, adjust the model and rerun the simulation.

![Figure-33](images/fig33_run_results.png)

*Figure-33. The Adams View: Run the Simulation and View Results*

## Ch. 8 Future Scope

Now that the fundamentals are firmly established, we’ve successfully modeled the Free Falling Ball, tackled the Projectile Motion (launched at 60° with an initial velocity of 5 m/s), and explored the dynamics of the Inclined Friction Plane in both theoretical and simulated scenarios. It’s time to raise the bar and confront more complex engineering challenges.

Looking ahead, we are eager to apply the understanding and techniques developed in these initial explorations to scenarios that have tangible relevance and impact in practical engineering contexts. Here’s what lies on the roadmap:

1. **Robotic Arm Design:** We’ll delve deeply into Simscape’s capabilities for integrating control systems, focusing on accurately modeling multi-joint actuation, and striving for a high level of precision in movement and positioning. This will involve not only simulating mechanical motion but also examining how control algorithms interact with physical constraints and joint dynamics to achieve real-world performance targets.
2. **3D Crane with a Rotating Boom:** Adams View will serve as the primary tool here. Our approach will involve dissecting the crane’s kinematic chains, systematically analyzing the distribution of reaction forces throughout the structure, and evaluating the ways in which these heavy-duty mechanisms respond and adapt to variable loads during operation. Special attention will be paid to understanding stress points and potential failure modes under realistic working conditions.

At this stage, the work transcends being merely academic exercises. The challenges tackled by these models will push the boundaries of what “usability” and “efficiency” mean when translated from idealized theory into the unpredictable, hands-on environment of real engineering practice. The upcoming projects will demand a balance of robust theoretical analysis and practical problem-solving, offering a true test of how well simulation tools and modeling strategies perform in the face of genuine complexity and operational demands.

## Ch. 9 References

- MATLAB (https://fr.mathworks.com/help/?s_tid=user_nav_help)
- Adams View (https://hexagon.com/products/product-groups/computer-aided-engineering-software/adams)
- Book_Adams-Tutorial book-3rd Edition
- https://webthesis.biblio.polito.it/17488/1/tesi.pdf
- https://www.scipedia.com/public/Chavez-Olivares_et_al_2022a
- https://pure.tue.nl/ws/files/4339937/614916.pdf
- https://www.techscience.com/rimni/v38n2/58114
- https://www.youtube.com/watch?v=WNrkxvQBQGU&list=PLOqtYFfjnAneqdgYByjpd51YTBvYfsYCR
