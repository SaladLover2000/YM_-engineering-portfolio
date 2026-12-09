from html import escape as e
from hashlib import sha256
import json
from pathlib import Path
import shutil
OUT=Path('dist')
STYLE_VERSION=sha256((OUT/'style.css').read_bytes()+(OUT/'editorial.css').read_bytes()).hexdigest()[:12]
MECH_CATALOG='https://wpi.cleancatalog.net/robotics-engineering-mechanical-and-materials-engineering/rbe-4322me-4322-0'
SENSING_CATALOG='https://wpi.cleancatalog.net/robotics-engineering/rbe-2002'
NAV_CATALOG='https://wpi.cleancatalog.net/robotics-engineering/rbe-3002'
PANAMA_CENTER='https://www.wpi.edu/project-based-learning/project-based-education/global-project-program/project-centers/panama-city-panama-project-center-iqp'
WPI='https://www.wpi.edu/academics/study/robotics-engineering-bs'
MQP='https://www.wpi.edu/academics/departments/robotics-engineering/academics/major-project'
ME='https://mitcommlab.mit.edu/meche/commkit/portfolio/'
AA='https://mitcommlab.mit.edu/aeroastro/commkit/portfolios/'
LINKEDIN='https://www.linkedin.com/in/yasmine-muniz-diaz-2a3675387/'
HORIZON_CREDIT='https://science.nasa.gov/earth/earth-observatory/nighttime-over-the-eastern-pacific-154648/'
ORBIT_CREDIT=f'<a class="orbit-credit" href="{HORIZON_CREDIT}">Earth from the ISS · NASA / Expedition 72</a>'
NASA_GALLERY='https://www.nasa.gov/international-space-station/space-station-gallery/'
NASA_HOSC='https://www.nasa.gov/technology/mission-essential-the-huntsville-operations-support-center/'
NASA_MSFC='https://www.nasa.gov/marshall/'
NASA_JSC='https://www.nasa.gov/johnson/'
PRAD='https://www.wpi.edu/people/faculty/pradhakrishnan'
HYERS='https://www.wpi.edu/people/faculty/rwhyers'
BRACKER='https://www.wpi.edu/people/faculty/gbracker'
NASA_RACK='https://www.nasa.gov/image-article/astronaut-megan-mcarthur-configures-an-express-rack/'
ROXY_PAPER='https://ntrs.nasa.gov/citations/20230018323'
ROXY_PDF='https://ntrs.nasa.gov/api/citations/20230018323/downloads/Mini-ROXY%20White%20Paper_Issue1_for%20review.pdf'
AIRBUS_ROXY='https://www.airbus.com/en/newsroom/press-releases/2020-10-roxy-turns-moon-dust-into-oxygen'
LUNABOTICS_RULES="https://static1.squarespace.com/static/5ab00c731aef1d58278394c4/t/6aac2549f6617144f1ff4387/1789666633108/Lunabotics%2BGuidebook%2B2027-%2B9-17-26.pdf#page=43"
NASA_LUNABOTICS='https://www.nasa.gov/learning-resources/lunabotics-challenge/'
OCW='https://ocw.mit.edu/courses/1-012-introduction-to-civil-engineering-design-spring-2002/pages/projects/design_portfolio/'
CAD=[
 ('rack-system-dec05.png','Rack mockup assembly','Latest two-bay CAD showing the rack controls and stages. The arm geometry is still in revision.','1487','720'),
 ('arm-revision-dec05.png','Carriage-mounted arm','Close-up of the right-side linkage, servos and mounting interface under revision.','945','540'),
 ('control-panel-drawing.png','Control-panel layout drawing','Dimensioned 449 × 200 mm layout study for the terrestrial mockup. Not a flight-hardware drawing.','1680','1042'),
 ('version-3-arm-folded.png','Earlier folded arm','Earlier packaging study. The CAD pose does not establish clearance inside a locker.','816','666'),
 ('iteration-1-gripper.png','First-iteration gripper','CAD shows two meshing gears and linkages that move the opposing jaws.','1122','625'),
 ('cartesian-ros2-terminal-poster.jpg','ROS 2 / RViz baseline','The earlier Cartesian gantry in RViz.','1120','816')
]
def record(slug,title,category,date,status,role,preview,summary,blocks,evidence=(),table=None):
 return dict(slug=slug,title=title,category=category,date=date,status=status,role=role,preview=preview,summary=summary,blocks=blocks,evidence=evidence,table=table)
P=[
record('express-rack','ISS EXPRESS Rack Robot','Space robotics','Jun. 2026–present','Ongoing independent study','NASA OSTEM intern → WPI independent study',0,
'Redesigned a meter-scale gantry into an articulated arm on a vertical stage, targeting stowage in a single ISS Middeck Locker.',
[('Research Motivation','Robotic systems operating inside spacecraft must balance compact stowage with the workspace and manipulation capabilities required for their tasks. This project investigates how a manipulator can fit inside a single ISS Middeck Locker while maintaining access to selected EXPRESS Rack controls and storage modules.'),
('Design Evolution','The initial Cartesian architecture offered rack-wide coverage. After simulating it in ROS 2 and evaluating a folding gantry, I switched to an articulated manipulator mounted on a vertical linear stage with 220 mm of planned travel. The stage provides vertical positioning, and the arm configurations shape how the tool approaches the rack.'),
('Mechanical Design and Development','I began this project at NASA Marshall Space Flight Center, where I designed a Cartesian gantry and robotic manipulator for an International Space Station (ISS) EXPRESS Rack mockup. I used actuator sizing, torque calculations, finite element analysis, and design trade studies to guide the mechanical development. I also prototyped a manual pose-teaching system using a four-servo arm, potentiometers, and an Arduino Mega.'),
('Planned experimental validation',"The next phase moves the redesign onto the physical mockup. I'll test:")], [0,1,3,5]),
record('mini-roxy','Mini-ROXY Regolith Flow','Experimental research','Jun. 2025–present','Ongoing experimental research','WPI student research lead · NASA OSTEM intern (Jun.–Aug. 2026)',('ISRU','Regolith handling experiments'),
'I lead WPI student research on lunar soil flow for Airbus’s Mini-ROXY. At NASA Marshall, I designed the vacuum-rated bell-jar system for VULCRA. The team’s test stand reached about 10⁻⁴ Torr and brought regolith-flow testing in-house.',
[('Research motivation','Airbus developed ROXY, short for Regolith to Oxygen and Metals Conversion, to extract oxygen and metals from lunar soil using molten-salt electrolysis. Mini-ROXY investigates the feasibility of extracting oxygen from lunar regolith to support future lunar exploration and reduce dependence on resources transported from Earth. My research focuses on feeding simulant into the reactor. Differences in grain size, shape, and cohesion can affect whether material passes through an opening or clogs.'),
('Mini-ROXY research','I lead the WPI student research under Professor Robert W. Hyers. I plan experiments with Airbus engineers, document the setup and observations, and coordinate sample preparation for follow-on tests at WPI.'),
('Experimental hardware development: VULCRA','At NASA Marshall, I designed the vacuum-rated bell-jar system for the Vacuum Unit for Lunar Conditions and Regolith Analysis (VULCRA), machined project hardware, and helped develop the funnel-flow and tilting-plate test setup. The team’s bell-jar setup achieved about 1 × 10⁻⁴ Torr. It gave the Materials Levitation Laboratory an in-house capability for future granular-material studies under vacuum without relying on a separate planetary chamber. Reduced pressure lets us study material handling with less influence from the surrounding gas, while the tests still run under Earth gravity.'),
('Experimental methodology','I worked with another intern on the Phase B1 regolith-flow tests at NASA Marshall. A solenoid-actuated trap door released simulant into the funnel. We tested LHS-1, LMS-1, and JSC-1A with interchangeable openings spanning 10 to 20 mm, with three to five trials for selected configurations. Top and side cameras recorded flow through the funnel, pile formation, and clogging. We visually estimated how much simulant passed through from photographs of the material left in the funnel. We assessed the angle of repose from the slope of the deposited pile. A separate tilting-plate test identified the angle at which material started to slide under Earth’s gravity. That angle can inform feed-surface design, while the required angle under lunar gravity remains unknown.'),
('Preliminary experimental results','One successful LHS-1 run at 14 mm leaves the minimum reliable opening undetermined. The 10 mm clogging prompted us to consider a larger feed opening in the design. LMS-1 flowed during testing. JSC-1A caught in the solenoid spring, motivating a proposed spring guard.'),
('Material characterization','At WPI’s Gateway Park, I used a tabletop laser setup to scan a lunar regolith simulant sample. I’m interested in comparing sample characteristics with whether each simulant flows or clogs in the same fixture.'),
('Ongoing research','I’m preparing samples and coordinating follow-on work with Professor Hyers and Airbus engineers. Two questions from the Marshall tests are whether LHS-1 flows consistently through openings between 10 and 14 mm and how its flow behavior compares with that of the other simulants under the same conditions.'),
('Research implications','This research has strengthened my interest in designing mechanical systems around the properties of the materials they handle. Investigating regolith flow, clogging, and interference with mechanical components has shown me how experimental findings can inform mechanism design, hardware geometry, and material-handling strategies for lunar exploration.')]),
record('lunabotics','NASA Lunabotics Lunar Rover Mobility','Senior capstone (MQP)','Aug. 2026–present','In progress','Wheel assembly design · Deliverables lead · Terramechanics analysis',('4 wheels','Two-wheel rocker concept'),
'I designed the complete wheel assembly. Under conservative BP-1 soil assumptions, my two-wheel-drive model puts the traction limit below grade resistance above about 22°.',
[('Project motivation','As part of NASA’s Lunabotics Challenge, our WPI senior capstone team is developing a robotic system for lunar construction. My work focuses on the mechanical design and terrain performance of the rover’s mobility system, particularly wheel geometry and wheel–soil interaction.'),
('Mobility design constraints','The current rover CAD uses a four-wheel layout based on a two-wheel rocker. In comparing mobility concepts, I weighed traction and obstacle clearance against added mass and mechanical complexity. The table lists the inputs I used to compare wheel sizes and analyze slope climbing.'),
('Mechanical design and development','I designed the complete rover wheel assembly, including the hub, side plates, spokes, and tread. I explored spoke geometries to balance material usage and structural requirements, while incorporating raised tread bars intended to improve soil engagement. I used MATLAB to evaluate the effects of wheel diameter and width on predicted sinkage within the fabrication constraints. The modeled wheel is 90 mm wide, within the 100 mm study limit. I also researched suspension and drivetrain architectures, evaluated mobility concepts using a decision matrix, and led coordination of team deliverables.'),
('Terramechanics modeling','The preliminary MATLAB model uses Earth gravity (9.81 m/s²) to represent terrestrial testing and assumes that all four wheels share the 60 kg rover’s normal load equally, while only the two front wheels are driven. Grade resistance acts on the full rover and is split between those driven wheels. The equal-load approximation omits suspension load transfer. I estimated static sinkage by integrating a simplified linear pressure–sinkage relationship over the contact patch and matching the resulting support force to the wheel’s normal load. For the traction sensitivity study, I used a Mohr–Coulomb shear limit with friction angles of 39–51° and cohesion of 0–2 kPa for BP-1, using the ranges reported in NASA’s Lunar Regolith Simulant User’s Guide. I multiplied the limiting traction force by wheel radius to estimate the torque the soil could transmit.'),
('Preliminary analytical results','The model predicted about 4.8 mm of static sinkage for a 300 mm diameter, 90 mm wide wheel on a 10° slope in loose BP-1. The 300 mm by 90 mm candidate gave me a baseline for comparing how other diameters and widths affect predicted sinkage and ground clearance. At 30°, grade resistance alone requires 22.1 N·m per driven wheel. The modeled traction limit ranges from 15.5 to 25.6 N·m per driven wheel across the BP-1 friction and cohesion assumptions. Under conservative BP-1 assumptions, grade resistance crosses the lower traction limit at about 22°. At 30°, the upper bound leaves only about 3.5 N·m per driven wheel before rolling resistance and other losses. The reduced margin motivates further evaluation of drivetrain configurations and wheel-load distribution.'),
('Planned experimental validation','We plan to evaluate the wheel assemblies on the fully integrated rover under representative loading and terrain conditions. Physical testing will allow us to compare measured traction and sinkage with the analytical predictions, with potential additional evaluation of wheel slip and slope-climbing performance.')],table=('Design study inputs',['Design parameter','Design study value'],[['Vehicle mass','60 kg'],['Maximum wheel diameter for design study','300 mm'],['Maximum wheel width for design study','100 mm'],['Slope used for static sinkage','10°'],['Slope-climbing cases','20–30°']])),
record('solidification','ISS Solidification Analysis','Computational research','Jan. 2024–May 2026','Computational analysis completed','Undergraduate research assistant · Computational analysis',('b₀–b₆','Shape coefficients extracted'),
'Developed computer vision tools using C++ and OpenCV to extract sample contours, calculate Legendre shape coefficients, estimate volume, and investigate intensity variations in experimental footage from the International Space Station.',
[('Research motivation','Containerless processing lets researchers study how molten samples cool and solidify without direct contact with a crucible or mold. I developed computational tools to analyze high-speed footage of levitated samples from International Space Station experiments.'),
('Quantitative shape analysis','I developed C++, Python, and OpenCV tools to extract the sample boundary and fit its shape. The pipeline exported numerical records of Legendre coefficients, estimated volume, and R² fit-quality metrics, alongside processed AVI videos. The Legendre coefficients b₀ through b₆ describe the fitted contour in a compact form that can be tracked from frame to frame.'),
('Shape-fitting evaluation','I compared contour overlays with the coefficient of determination (R²) to assess agreement between the fitted geometry and the extracted boundary. Inspecting the overlay helped identify boundary errors associated with reflections and uneven lighting.'),
('Intensity and contrast analysis','I used a sample-following mask to isolate the droplet and trimmed the bright rim before analyzing the interior. I smoothed each frame, compared it with a more heavily blurred copy, and used morphological filtering to reduce isolated detections and close small gaps. Overlay colors represent bands of local intensity contrast.'),
('Method comparison and limitations','Laplacian edge detection and frame differencing picked up noise, reflections, and lighting changes. Cumulative intensity maps made those responses difficult to distinguish, while regional brightness profiles gave a smoother signal. These outputs helped visualize intensity changes. Establishing a physical solidification front or growth rate would require independent validation.')]),
record('warehouse','Warehouse Pick-and-Place','RBE 2001 · Course Project','2025','Course project','Team design and prototyping',('2 DOF','Translational parallel mechanism'),
'Contributed to CAD and prototyping for a two-degree-of-freedom manipulator whose paired four-bar links keep the end effector level as it moves boxes between shelves.',
[('Design problem','Move a box between shelf locations while keeping the end effector level. The mechanism had to use a small set of provided motors and servos.'),
('Design approach','The team used paired four-bar links to constrain the end-effector orientation, gear reduction on the driven axis to increase available torque, and 3D-printed parts for the assembly.'),
('What I worked on','I built and iterated on the mechanism as part of the course team. The prototype demonstrated the design problem at model scale; no placement-accuracy result is listed here.')]),
record('fruit-picker','Autonomous Fruit-Picking Robot','RBE 1001 · Course Project','2025','Course project','Team robot design',('RBE 1001','Robotics design project'),
'Built a course-scale robot for an autonomous fruit-picking task.',
[('Design problem','Combine motion, sensing and a mechanism that can interact with the objects in the course environment.'),
('My contribution','I worked on the team robot and its mechanical design. This project introduced me to the trade-offs between making a mechanism work on its own and making it work reliably with the rest of the robot.'),
('Engineering takeaway','Design the mechanism and its control sequence around the same approach and release geometry. This portfolio does not include quantitative pick rates.')]),
record('mechatronics','Linkage Modeling and Mechanism Analysis','ME/RBE 4322 · Course Project','Aug.–Oct. 2026','Coursework','Mechanical modeling and analysis',('6-bar','Linkage modeling study'),
'Modeled and analyzed a six-bar linkage and reverse-engineered mechanical transmission systems in a pencil sharpener and cordless drill.',
[('Project background','RBE 4322 / ME 4322 teaches how to model the behavior of mechatronic systems and predict how they respond over time. I applied kinematic modeling to a six-bar linkage and reverse-engineered two mechanical transmissions.'),
('Six-bar linkage','I modeled the six-bar linkage in Fusion 360 and used a separate PMKS+ model to cross-check my MATLAB kinematics. The assignment model uses link spans of about 0.57–2.58 m and Fusion 360 link masses of 8.35–36.62 kg. At a crank speed of about 23.1 rpm and with a 200 N load at the output, modeled dynamic input torque peaked near 142° at about 6.1 kN·m, roughly 2.4 times the static peak.'),
('Pencil sharpener teardown','Our team opened an electric pencil sharpener and traced how the motor drove the helical cutter. I examined the motor and exposed gears, then used section views to show how the gear stages, shafts, and bearings fit inside the housing. We also traced power through a cordless drill’s gearbox, clutch, and chuck.'),
('What I learned','I learned to check my MATLAB kinematics against a separate PMKS+ model, distinguish static from dynamic torque, and trace how torque moves from a motor through a gear train to the tool. Opening the sharpener and drill helped me connect parts I could inspect directly to the assumptions I used in a model.')]),
record('panama-iqp','AI-Assisted Robotics Education','FUNDESTEAM · Global Project','Aug.–Oct. 2025','Functional prototype and final report completed','Robotics knowledge-base development · Stakeholder research',('IQP','Robotics education project'),
'Development of a low-cost AI-assisted robotics learning platform in collaboration with FUNDESTEAM in Panama to support students preparing for the World Robot Olympiad (WRO).',
[('Project objective','Through WPI’s Panama City Project Center, our Interactive Qualifying Project (IQP) team collaborated with FUNDESTEAM, a nonprofit focused on expanding access to STEM and robotics education in Panama. We used archival research, semi-structured interviews, and ethnographic observation to study how disparities in funding, technology access, robotics equipment, and teacher training between public and private schools affect competition preparation. Our goal was to support students while encouraging independent problem-solving.'),
('Development and individual contributions','I organized the assistant’s robotics knowledge base around programming, mechanical design, hardware specifications, and competition rules. I also participated in educator interviews to help define what guidance the prototype should provide.'),
('Project outcomes and limitations','Our team completed a functional proof-of-concept AI assistant for the WRO RoboMission Senior category and submitted our final report on October 10, 2025. The modular architecture was designed to support expansion into additional competition categories and age divisions. Classroom testing with teachers and students was not completed during our fieldwork and was recommended for future development.')])
]
# Course reports, project notes and demonstrations supplied for the portfolio.
def updates(slug,**fields):
 next(p for p in P if p['slug']==slug).update(fields)
updates('fruit-picker',title='Fruit-Picking Robot (PiO)',date='Aug.–Oct. 2024',status='Subsystems demonstrated',role='Mechanical co-design of the claw and onboard bucket',
 summary='Mechanical design and prototyping of a mobile robot for harvesting and carrying model fruit in a simulated orchard.',
 blocks=[
 ('Project overview','Our RBE 1001 team built PiO to collect model fruit at different heights, carry it onboard, and deposit it in a wooden box. We used ultrasonic wall following and camera color signatures to find the fruit and collection box.'),
 ('Mechanical design','I co-designed the harvesting claw and onboard bucket. The claw grasped fruit and lowered it into the bucket, which was designed to hold two model fruits during transport. We raised the arm mount to preserve access to a sensor and the controller screen.'),
 ('Results and design limitations','The team demonstrated a single-fruit harvest and a separate box deposit. During testing, the repaired claw was misaligned, the raised arm could not reach the shortest trees, and low supports caught on a course bump. The team did not demonstrate a reliable end-to-end autonomous cycle.')])
updates('warehouse',title='Warehouse Robotic Manipulation',date='Oct.–Dec. 2024',category='RBE 2001 · Course Project',status='Prototype demonstrated',role='Team mechanism design, CAD and prototyping',
 summary='Mechanical design and prototyping of a two-degree-of-freedom robotic manipulator with a five-bar positioning mechanism and a pantograph that maintains end-effector orientation during object transfer.',
 blocks=[
 ('Project objective','In WPI’s RBE 2001 course, our team built a mobile manipulator to transfer boxes between shelf locations while keeping the end effector level and working within actuator and mechanical design constraints.'),
 ('Mechanism design','The Romi chassis served as the fixed link of a two-degree-of-freedom five-bar mechanism that positioned the gripper at different shelf heights. A pantograph linkage constrained gripper orientation as the positioning linkage moved. The prototype used geared drives and 3D-printed components.'),
 ('Mechanical design and development','I modeled mechanism components in CAD and helped assemble and refine the prototype. We modeled a shaft-connected link in SolidWorks using the default ABS material profile and an estimated 2.485 N compressive load. The peak von Mises stress was about 0.09 MPa in this static load case, far below the tensile yield stress of a reference ABS grade (45 MPa).'),
 ('Experimental results and limitations','We drove the robot to the warehouse, completed the shelf-to-shelf box transfers, and delivered a box to the proctor. The transfer sequence required two resets. The robot first stopped responding to serial commands. Later, a motor locked up when the linkage reached a singularity. That lockup showed why reaching each shelf position is insufficient: the path between those positions also has to avoid singular configurations.')])

P.extend([
 record('vision-sorting','Vision-Guided Robotic Manipulation','RBE 3001 · Course Project','Oct.–Dec. 2025','Sorting demonstrated','Camera calibration, computer vision, and software integration',('4 colors','Checkerboard sorting task'),
 'Development and integration of a vision-guided robotic manipulation system for autonomous object detection, localization, and sorting.',
 [('Project objective','As part of WPI’s RBE 3001 course, our team developed an OpenManipulator-X system to detect, localize, and sort colored objects into designated locations.'),
 ('Software development and integration','I calibrated the camera, developed the color-segmentation pipeline, and helped integrate it with the robot software. I also assisted with planning, debugging, and documenting the results.'),
 ('System methodology','We calibrated the camera with a checkerboard and used masks to isolate the workspace and segment objects by color. We converted detected centroids from image coordinates to target positions in the robot’s base frame, then used inverse kinematics and trajectory planning for the pick-and-place sequence.'),
 ('Experimental results and limitations','In the recorded team demonstration, the manipulator picked up four colored balls: red, orange, yellow, and green. Workspace and color masks were used to isolate the targets. Uneven lighting affected color segmentation, and intermittent servo torque loss was observed during repeated operation.')]),
 record('differential-drive','Differential-Drive Robot','ES 3011 · Control Engineering','Oct.–Dec. 2025','Course project','Team controls project',('1 m','Straight-leg course target'),
 'Worked on a team control project using an Arduino and two SmartMotors to command a differential-drive robot.',
 [('Design problem','Drive one meter forward, turn 180°, and return one meter toward the starting position. The class also evaluated travel time, endpoint error, and carrying a stack of lightweight blocks.'),
 ('Control approach','The assignment called for tuning a motor position or velocity PID loop to limit overshoot and steady-state error, then scripting the motion on Arduino.'),
 ('What the CAD shows','The retained image is the base model. The physical build had additional parts that aren’t represented in the saved model. The source is the course handout and base CAD, so the path and scoring criteria are requirements, not reported test results.')])
])
P.append(record('mobile-navigation','Autonomous LiDAR Mapping and Navigation','RBE 3002 · Course Project','Mar.–May 2026','Simulation completed','ROS 2 integration and autonomous navigation',('RViz','Mapping and navigation evidence'),
 'Integrated LiDAR and wheel odometry with SLAM Toolbox and Nav2 to implement autonomous mapping and navigation of a simulated environment using ROS 2.',
 [('Project objective','As part of WPI’s Unified Robotics IV: Navigation course, I implemented autonomous mapping, localization, and navigation for a simulated TurtleBot using ROS 2.'),
 ('System implementation','I integrated LiDAR scans and wheel odometry with SLAM Toolbox to generate an occupancy grid. I used Nav2 for goal-based navigation, Gazebo to simulate the robot, and RViz to inspect sensor data, localization, and coordinate-frame transforms.'),
 ('Simulation results','The simulated TurtleBot generated an occupancy grid of the maze and moved in response to assigned goal poses.')]))
P.append(record('mavac','NASA Marshall Mobile Manipulator (MAVAC)','NASA Marshall · Internship side project','Jun.–Aug. 2026','Communication tested on hardware','Embedded communications and system testing',('ESP32','Embedded communications'),
 'Built and tested the communications link between a Clearpath Husky A200 mobile base and a Universal Robots UR5 arm during my NASA Marshall internship.',
 [('Project background','At NASA Marshall, I worked on a mobile manipulator known as MAVAC. It pairs a Clearpath Husky A200 wheeled base, which moves the platform, with a Universal Robots UR5 arm, which can reach and manipulate objects. My part was getting the two systems to exchange commands and status without relying on an external Wi-Fi network.'),
 ('What I built','I developed the ESP32-based wireless link and wrote the embedded software for two-way communication. I defined the messages the systems would use to send commands and report status, then integrated the Husky’s onboard Linux computer with the UR5 control system.'),
 ('How I tested it','I tested the link on the integrated hardware, checking that commands and status messages traveled in both directions. The photo shows the Husky, mounted arm and prototype electronics. My work was on the communication between those systems, not on designing the base or arm.')]))
P.append(record('romi-sensing','Autonomous Mobile Manipulation','RBE 2002 · Course Project','Mar.–May 2025','Hardware demonstrations completed','Embedded C++ · sensor integration and testing',('Romi','Physical mobile robot'),
 'Embedded C++ development and sensor integration for autonomous navigation, target detection, and payload manipulation using a Pololu Romi mobile robot.',
 [('Project objective','In WPI’s Unified Robotics II: Sensing and Perception in Robotics, our team developed autonomous navigation, sensing, and payload-handling behaviors on a physical Pololu Romi.'),
 ('Embedded software development','I integrated ultrasonic distance readings for target approach, helped develop waypoint navigation using the robot’s updated pose estimate, and read the payload load cell through an HX711 amplifier. The robot switched from navigating to approaching the target, then from driving to handling the payload.'),
 ('Sensor calibration and perception','I worked on gyroscope calibration and combined gyroscope and accelerometer measurements to estimate robot inclination. Our team used AprilTags as visual navigation targets and LEDs to indicate the robot’s operating state.'),
 ('Experimental results','Our team demonstrated autonomous approach to a tagged container, lifting it by its handle, and turning with the payload on a marked tabletop course. A separate driving test demonstrated motion and turning on the course.'),
 ('Technical insights','Hardware testing strengthened my understanding of the relationship between sensor measurements, behavior control, and actuator response. Evaluating these functions separately helped me identify whether unexpected robot behavior originated from sensor noise, behavior transitions, or motion commands.')]))
LEARNING={
 'fruit-picker': 'Mounting a single-joint arm sets its reachable arc. Raising the mount put the shortest trees outside that arc. That experience taught me to check reachable workspace early, a design constraint I now consider when developing my ISS EXPRESS Rack manipulator.',
 'express-rack': "The central challenge in this project is balancing compact stowage with the workspace and dexterity needed for manipulation. I'm interested in how mechanical architecture, joint placement, and link geometry shape these trade-offs, and how the same principles apply to other robots that must pack tightly before they work, from spacecraft interiors to lunar surface systems.",
 'lunabotics': 'This project has strengthened my understanding of how terrain properties, wheel geometry, and load distribution influence robotic mobility. The traction analysis demonstrated the importance of evaluating wheel design and drivetrain architecture together, particularly when operating in environments where available traction limits mechanical performance.',
 'solidification': 'This research developed my understanding of how computational methods can support experimental investigations. Processing experimental footage, evaluating numerical shape fits, and comparing image-processing techniques taught me to distinguish meaningful physical information from artifacts introduced by measurement and analysis methods.',
 'mavac': 'I learned to define what each subsystem sends and expects back, then verify the exchange in both directions on the connected hardware rather than testing the arm and base only in isolation.',
 'panama-iqp': 'Collaborating with FUNDESTEAM and robotics educators showed me how stakeholder needs, resource constraints, and technical feasibility shape system requirements. Building the knowledge base gave me experience translating robotics concepts into structured technical guidance students could use to develop their own solutions.',
 'fruit-picker': 'I learned to test pickup and deposit separately before combining them. The demo also showed me that a small change in claw alignment, mounting height, or ground clearance can stop a mechanism that worked on its own.',
 'warehouse': 'This project showed me how a positioning linkage and an orientation constraint can work together. Testing the physical mechanism taught me to check gripper orientation and joint configurations along the full transfer path. I now apply that same check when evaluating how my ISS EXPRESS Rack manipulator reaches rack controls.',
 'vision-sorting': 'The arm’s grasp target started as a centroid in a color mask. Uneven lighting could affect that detection before we converted it into a target in the robot’s base frame. Intermittent servo torque loss presented a separate challenge during execution. The project taught me to check the detected target, the frame conversion, and the arm’s motion separately when debugging a pick.',
 'differential-drive': 'I learned to connect PID tuning to physical behavior: overshoot affects where the robot stops, while steady-state error affects whether it reaches the target at all. The out-and-back assignment made it clear that a turn error can carry into the return leg.',
 'mobile-navigation': 'This project developed my understanding of mobile robot localization, wheel odometry drift, and LiDAR-based SLAM. Examining the transforms from odom to base_link and from map to odom helped me understand how a robot maintains a continuous local pose estimate while correcting its global position through scan matching.',
}
for project in P:
 block=project['blocks']
 if block[0][0]=='Design problem': block[0]=('Project background',block[0][1])
 learning_heading = {'express-rack':'Research implications','lunabotics':'Engineering implications','solidification':'Research implications','mobile-navigation':'Technical insights','vision-sorting':'Technical insights','panama-iqp':'Project insights','romi-sensing':'Technical insights'}.get(project['slug'],'What I learned')
 if project['slug'] in LEARNING: block.append((learning_heading,LEARNING[project['slug']]))
 assert block[0][0] in ('Project background','Project overview','Research Motivation','Research motivation','Project motivation','Project objective') and sum(h==learning_heading for h,_ in block)==(project['slug']!='mini-roxy'),project['slug']

COURSE_OUTCOMES=[
 ('RBE 1001 · Introduction to Robotics','fruit-picker'),
 ('RBE 2001 · Unified Robotics I: Mechanical Applications in Robotics','warehouse'),
 ('RBE 2002 · Unified Robotics II: Sensing and Perception in Robotics','romi-sensing'),
 ('RBE 3001 · Unified Robotics III: Manipulation','vision-sorting'),
 ('RBE 3002 · Unified Robotics IV: Navigation','mobile-navigation'),
 ('RBE 4322 / ME 4322 · Modeling and Analysis of Mechatronic Systems','mechatronics'),
]
def coursework():
 case_links=[]
 for title,slug in COURSE_OUTCOMES:
  project=next(p for p in P if p['slug']==slug)
  learned=next(t for h,t in project['blocks'] if h in ('What I learned','Technical insights'))
  case_links.append(f'<li><a href="../projects/{slug}/">{e(title)}</a><p>{e(learned)}</p></li>')
 case_links.append('<li><a href="https://wpi.cleancatalog.net/engineering-science-interdisciplinary-mechanical-and-materials-engineering/es-3003">ES 3003 · Heat Transfer</a><p>I learned to use energy balances and thermal resistances to model conduction and convection, and to check when temperature variations within a solid are large enough that a lumped model is not appropriate.</p></li>')
 return '<ul class="course-outcomes">'+''.join(case_links)+'</ul>'

MEDIA={
 'vision-sorting':[
 ('sorter-bench','OpenManipulator-X bench setup','The arm and camera use the same checkerboard reference to find object positions.',False),
 ('sorter-calibration','Camera reprojection error','Intrinsic camera calibration results showing a mean reprojection error of 0.45 pixels across the calibration images.',False),
 ('sorter-centroids','Detected objects on the checkerboard','Color masks and centroid localization produce the targets supplied to the robot.',False)],
 'differential-drive':[
 ('controls-base-model','Differential-drive base CAD','Saved base model only. The physical class robot had additional parts.',False)],
 'warehouse':[
 ('warehouse-assembly','Warehouse mechanism assembly','CAD showing the shelf and the linkage used to position the tool.',False),
 ('warehouse-linkage-stress','Linkage stress study','Course simulation view, not a measured load test.',False)],
 'fruit-picker':[
 ('pio-claw','PiO claw and arm','The pink claw is mounted on the one-degree-of-freedom arm.',False),
 ('pio-bucket','Onboard bucket','The receptacle catches the model fruit after the claw lowers.',False),
 ('pio-single-harvest','Single harvest','The robot approaches a tree, grasps one model fruit, and transfers it toward the onboard bucket.',True),
 ('pio-deposit','Separate box-deposit test','The robot lowers its deposit mechanism and releases the model fruit into a wooden collection box.',True),
 ('pio-claw-closeup','Claw close-up','A closer view of the claw engaging one model fruit.',True)]
}
def course_media_item(item,root='../../', *, caption_title=True):
 slug,title,caption,is_video=item
 q=root+'assets/wpi-robotics/'+slug
 if is_video:
  asset=f'<video controls playsinline preload="none" poster="{q}.jpg" aria-label="{e(title)}"><source src="{q}.mp4" type="video/mp4"><a href="{q}.mp4">Open video</a></video>'
 else:
  asset=f'<a href="{q}.png"><img src="{q}.png" loading="lazy" alt="{e(title)}"></a>'
 prefix=f'<strong>{e(title)}.</strong> ' if caption_title else ''
 return f'<figure>{asset}<figcaption>{prefix}{e(caption)} <a href="{q+(".mp4" if is_video else ".png")}">{"Open clip" if is_video else "Open full size"}</a></figcaption></figure>'
def course_thumbnails(slug):
 if slug=='fruit-picker':
  return '<figure class="summary-cad"><a href="fruit-picker/"><img src="../assets/wpi-robotics/pio-full-robot.webp" width="360" height="640" loading="lazy" alt="Full PiO fruit-harvesting robot on its test course, showing the wheeled base, arm and pink claw"></a><figcaption>PiO prototype during orchard testing.</figcaption></figure>'
 if slug not in MEDIA:return ''
 first=MEDIA[slug][0];return f'<figure class="summary-cad"><a href="{slug}/"><img src="../assets/wpi-robotics/{first[0]}.png" loading="lazy" alt="{e(first[1])}"></a><figcaption>{e(first[1])}</figcaption></figure>'
SOLID_MEDIA=[
 ('Boundary and brightness diagnostics',[
  ('solidification-laplacian','Laplacian edge overlay','Blue marks show the edge filter response along the boundary and at bright features inside the sample.',False),
  ('solidification-graph','Vertical brightness profile','Mean grayscale intensity by image row.',False),
  ('growth-map','Cumulative intensity-change map','The map accumulates changes between consecutive grayscale frames.',True),
 ]),
 ('Processed contrast overlays',[
  ('processed-test-1','Broad contrast bands','Large yellow regions show broad areas of local contrast.',False),
  ('processed-test-2','More finely separated contrast bands','The output separates the rim and interior into more distinct local contrast bands.',False),
 ]),
]

EVIDENCE={
 'romi-sensing':[
  ('project-evidence/romi-payload.jpg','Romi tagged-container pickup','Autonomous container approach and lifting demonstration.', 'romi-payload.mp4',None),
  ('project-evidence/romi-drive.jpg','Romi tabletop driving test','Romi driving and turning on the marked tabletop course.', 'romi-drive.mp4',None)],
 'express-rack':[
  ('rack-system-dec05.png','First articulated-arm iteration','First articulated-arm iteration on the two-bay mockup.',None,None),
  ('project-evidence/nasa-flight-rack.jpg','EXPRESS Rack aboard the ISS','Megan McArthur configures an EXPRESS Rack in Destiny. Reference photograph, NASA, 2021.',None,NASA_RACK)],
 'mini-roxy':[
  ('project-evidence/vulcra-chamber.webp','VULCRA vacuum chamber','The assembled VULCRA test stand. I designed its vacuum-rated bell-jar system.',None,None),
  ('project-evidence/vulcra-fixture.webp','Regolith test fixture','Interior view of the funnel assembly and checkerboard target.',None,None),
  ('project-evidence/mini-roxy-regolith-pile.webp','Regolith pile on the tilting plate','View through the chamber window showing a pile of lunar soil simulant on the plate below the outlet.',None,None),
  ('project-evidence/vulcra-cad.webp','VULCRA assembly CAD','CAD of the chamber and internal test fixture.',None,None),
  ('project-evidence/mini-roxy-laser.webp','Laser scanning a Mini-ROXY sample','Tabletop laser scan of a simulant sample at WPI.', 'mini-roxy-laser.mp4',None)],
 'lunabotics':[
  ('project-evidence/rover-full-assembly.webp','Full four-wheel rover assembly','Team rover assembly CAD showing the four-wheel chassis and where my wheel assemblies fit.',None,None),
  ('project-evidence/rover-wheel-first-sketch.webp','Hand sketch of the first Lunabotics wheel design','My first wheel design iteration explored a five-spoke layout, a central hub, and raised tread bars.',None,None),
  ('project-evidence/rover-wheel-exploded.webp','Exploded CAD view of the Lunabotics rover wheel','Exploded view of the wheel assembly I designed, showing how the hub, side plates, spokes, and tread fit together.',None,None),
  ('project-evidence/rover-wheel-assembly.webp','Rover wheel assembly CAD','Wheel assembly CAD showing the hub, spokes and tread.',None,None),
  ('project-evidence/rover-staggered-spokes.webp','Staggered spoke layout','Front view used to check the spoke geometry and angular offset during wheel design.',None,None),
  ('project-evidence/wheel-simulation.jpg','3D wheel contact simulation','Early MATLAB visualization of modeled contact pressure under a wheel in loose BP-1. It uses a model configuration separate from the updated quantitative analysis.', 'wheel-simulation.mp4',None),
  ('project-evidence/rover-uneven-bp1.jpg','Driven wheel over uneven BP-1','Early uneven-terrain study showing how modeled sinkage varies along the profile as local slope changes. It uses a model configuration separate from the updated quantitative analysis.', 'rover-uneven-bp1.mp4',None)],
 'mavac':[
  ('project-evidence/mavac-husky.webp','Husky mobile manipulator','The Clearpath mobile base, mounted robot arm, and prototype electronics.',None,None)],
 'warehouse':[
  ('project-evidence/warehouse-prototype.jpg','Physical warehouse robot prototype','Mobile manipulation platform and linkage assembly.',None,None)],
 'mechatronics':[
  ('project-evidence/me4322-fusion.webp','Fusion 360 six-bar linkage model','The CAD model provided the link geometry and mass properties for the analysis.',None,None),
  ('project-evidence/me4322-pmks.webp','PMKS+ kinematic model','I used a separate PMKS+ model to check the MATLAB kinematics.',None,None),
  ('project-evidence/me4322-input-torque.webp','Static and dynamic input torque','Modeled static and dynamic input torque over one crank revolution.',None,None)],
 'panama-iqp':[
  ('project-evidence/panama-team.webp','WPI project team with competition materials','Our WPI IQP team with robotics competition materials during the FUNDESTEAM project in Panama.',None,None),
  ('project-evidence/panama-discussion.webp','FUNDESTEAM project discussion','A group discussion during the FUNDESTEAM project in Panama.',None,None),
  ('project-evidence/fundesteam-tutor.jpg','Robotics assistant conversation','Prototype AI assistant providing programming and troubleshooting guidance for robotics competition preparation.',None,None)],
 'mobile-navigation':[
  ('project-evidence/mobile-gazebo-rviz.jpg','Simulated navigation in RViz','RViz visualization of the relationships between the map, odometry, and robot base coordinate frames.', 'mobile-gazebo-rviz.mp4',None),
  ('project-evidence/mobile-rviz.webp','Occupancy grid in RViz','LiDAR-based occupancy mapping and robot localization using SLAM Toolbox in ROS 2.',None,None)],
}
MECH_LAB=[
 ('project-evidence/me4322-gearbox.webp','Exposed sharpener gearbox','With the cover removed, the molded gears and their mounting points are visible.',None,None),
 ('project-evidence/me4322-assembly-drawing.webp','Pencil sharpener assembly drawings','Exterior, section, and gear-train views show how the motor and cutter are arranged inside the housing.',None,None),
 ('project-evidence/me4322-dc-motor.webp','Brushed DC motor and pinion','The battery-powered sharpener’s plastic pinion mounts directly to the motor shaft.',None,None),
 ('project-evidence/me4322-open-housing.webp','Open sharpener housing','Side view of the disassembled sharpener shows the motor beside the internal housing.',None,None),
 ('project-evidence/me4322-gear-model.webp','Gear-train CAD model','CAD view of meshing gears and their axes, shown separately from the photos of the physical hardware.',None,None),
 ('project-evidence/me4322-section-view.webp','Sharpener side section','A section view traces the drivetrain from the DC motor through the intermediate shafts to the cutter shaft.',None,None),
]
FEATURED=('express-rack','mini-roxy','lunabotics','solidification')
def evidence_figure(item, root, destination=None):
 src,title,caption,clip,credit=item
 url=f'{root}assets/{src}'
 if clip and destination is None:
  media=f'<video controls playsinline preload="none" poster="{url}" aria-label="{e(title)}"><source src="{root}assets/project-evidence/{clip}" type="video/mp4"></video>'
 else:
  media=f'<a href="{destination or url}"><img src="{url}" loading="lazy" alt="{e(title)}"></a>'
 citation=f' <a href="{credit}">Photo source</a>' if credit and destination is None else ''
 return f'<figure class="summary-cad evidence-figure">{media}<figcaption>{e(caption)}{citation}</figcaption></figure>'
def solid_item(item):
 slug,title,caption,still=item
 base='../../assets/solidification/'+slug
 if still:
  media=f'<a href="{base}.png"><img src="{base}.png" loading="lazy" alt="{e(title)}"></a>'
 else:
  media=f'<video controls autoplay muted loop playsinline preload="metadata" aria-label="{e(title)}" poster="{base}.png"><source src="{base}.mp4" type="video/mp4"><a href="{base}.mp4">Open video</a></video>'
 target=f'{base}.png' if still else f'{base}.mp4'
 label='Open full-size image' if still else 'Open full-size video'
 return f'<figure class="solid-figure">{media}<figcaption><strong>{e(title)}</strong><p>{e(caption)}</p><a href="{target}">{label}</a></figcaption></figure>'
def solid_demonstrations():
 entries=[]
 for title,items in SOLID_MEDIA:
  figures=''.join(solid_item(item) for item in items)
  comparison=''
  if title=='Processed contrast overlays':
   comparison='<p>The two exports each contain 739 frames. The false-color overlays represent local grayscale intensity contrast rather than measured temperature or identified material phases. Broad bands make large areas of contrast easier to see, while finer bands preserve more detail at the rim and inside the sample.</p>'
  entries.append(f'<section class="solid-era"><header><h3>{e(title)}</h3>{comparison}</header><div class="solid-media">{figures}</div></section>')
 return ''.join(entries)
def header(root=''):
 h=root or './'
 return f'<a class="skip" href="#main">Skip to content</a><header class="top"><div class="wrap nav"><a class="site-name" href="{h}">Yasmine Muniz-Diaz</a><nav aria-label="Primary"><a href="{h}">Home</a><a href="{h}projects/">Projects</a></nav></div></header>'
def footer(root=''):
 return f'<footer class="footer"><div class="wrap foot"><p><strong>Yasmine Muniz-Diaz</strong> · WPI Robotics &amp; Mechanical Engineering</p><div class="foot-links"><a href="{root or "./"}#main">Back to portfolio</a></div></div></footer>'
def page(title,body,root=''):
 return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="Engineering student portfolio for Yasmine Muniz-Diaz, WPI Robotics and Mechanical Engineering."><title>{e(title)} | Yasmine Muniz-Diaz</title><link rel="stylesheet" href="{root}style.css?v={STYLE_VERSION}"><link rel="stylesheet" href="{root}editorial.css?v={STYLE_VERSION}"></head><body>{header(root)}{body}{footer(root)}</body></html>'
def figure(i,root='',hero=False):
 src,name,desc,w,h=CAD[i]; url=f'{root}assets/{src}'
 lazy='' if hero else ' loading="lazy"'
 return f'<figure><a href="{url}" aria-label="Open full-size {e(name)}"><img src="{url}" width="{w}" height="{h}"{lazy} alt="{e(name)}: {e(desc)}"></a><figcaption><strong>{e(name)}</strong> {e(desc)} <a href="{url}">Open full size</a></figcaption></figure>'
def project_row(p):
 dest=f'projects/{p["slug"]}/'
 return f'<li><p class="tag">{e(p["category"])}</p><div><h3><a href="{dest}">{e(p["title"])}</a></h3><p>{e(p["summary"])}</p></div><span class="project-status">{e(p["status"])}</span></li>'
T=[
 ('JAN. 2024–MAY 2026','ISS Solidification Analysis','solidification','Extracted droplet contours, Legendre coefficients, and volume estimates from ISS research video.',None,'b₀–b₆'),
 ('MAR.–MAY 2025','Autonomous Mobile Manipulation','romi-sensing','Programmed sensing and movement for a Romi and tested tagged-container pickup on a physical course.',None,'RBE 2002'),
 ('JUN. 2025–PRESENT','Mini-ROXY Regolith Flow','mini-roxy','Lead WPI student research on lunar soil flow for Airbus’s Mini-ROXY. At NASA Marshall, I designed the vacuum-rated bell-jar system for VULCRA, the team’s regolith-flow test stand.',None,'ISRU'),
 ('AUG.–OCT. 2025','AI-Assisted Robotics Education','panama-iqp','Global project (IQP) in Panama. Built the robotics knowledge base for a World Robot Olympiad assistant with FUNDESTEAM.',None,'IQP'),
 ('OCT.–DEC. 2025','Vision-Guided Robotic Manipulation','vision-sorting','Calibrated the camera and developed color detection for a team sorting demonstration.',None,'RBE 3001'),
 ('MAR.–MAY 2026','Autonomous LiDAR Mapping and Navigation','mobile-navigation','Integrated LiDAR and wheel encoder data with SLAM Toolbox and Nav2 in ROS 2 to map and navigate a simulated maze with a TurtleBot.',None,'RViz'),
 ('AUG. 2026–PRESENT','NASA Lunabotics Lunar Rover Mobility','lunabotics','Senior capstone (MQP). Designed the complete wheel assembly and compared drivetrain and suspension concepts for a four-wheel rover.',None,'4 wheels'),
 ('AUG. 2026–PRESENT','Graduate-level independent study','express-rack','Through a graduate-level independent study at WPI, I’m continuing the ISS EXPRESS Rack robot project I began at NASA Marshall, with a focus on a compact arm that can reach rack controls.',None,'ISS'),
]
# Put current work first. Sort finished work by its end month (or term),
# not its start year. Keys are for ordering only; don't display invented dates.
ACTIVE=('express-rack','lunabotics','mini-roxy')
PROJECT_END={
 'mechatronics':(2026,10), 'mavac':(2026,8),
 'solidification':(2026,5), 'mobile-navigation':(2026,5),
 'vision-sorting':(2025,12), 'differential-drive':(2025,12),
 'panama-iqp':(2025,10), 'romi-sensing':(2025,5), 'warehouse':(2024,12), 'fruit-picker':(2024,10),
}
def project_date_key(slug):
 return (1,-ACTIVE.index(slug),0) if slug in ACTIVE else (0,*PROJECT_END[slug])
def home_timeline():
 research_order=('express-rack','mini-roxy','lunabotics','solidification')
 research=sorted((item for item in T if item[2] in research_order),key=lambda item:research_order.index(item[2]))
 coursework=sorted((item for item in T if item[2] not in research_order),key=lambda item:project_date_key(item[2]),reverse=True)
 columns=[]
 for heading,entries in (('Research',research),('Course & Team Projects',coursework)):
  rows=''.join(f'<li><p class="event-date">{e(d)}</p><div><h4><a href="projects/{slug}/">{e(n)}</a></h4><p>{e(desc)}</p></div></li>' for d,n,slug,desc,_,_ in entries)
  browse='<a class="editorial-link timeline-browse" href="projects/">Browse all project case studies</a>' if heading=='Course & Team Projects' else ''
  columns.append(f'<section><h3>{e(heading)}</h3><ol class="project-date-list">{rows}</ol>{browse}</section>')
 return f'<section class="home-chronology" id="timeline" aria-labelledby="timeline-title"><div class="wrap narrow-content"><header class="timeline-heading"><h2 id="timeline-title">Research &amp; Engineering Projects</h2></header><div class="timeline-columns">{"".join(columns)}</div></div></section>'
def head(id,k,title,sub=''):
 return f'<header class="section-head"><div><p class="eyebrow">{k}</p><h2 id="{id}-title">{title}</h2></div>'+ (f'<p>{sub}</p>' if sub else '') +'</header>'
by_slug={p['slug']:p for p in P}
def lines(entries):
 return ''.join(f'<article class="cv-entry"><p class="date">{e(d)}</p><h3>{e(n)}</h3><p>{e(desc)}</p></article>' for d,n,desc in entries)
exp=[
 ('Fall 2026–present','WPI · ISS robotics independent study','Redesigning the rack manipulator around locker stowage, carriage mounting, and access to selected rack controls.'),
 ('Jun. 2025–present','WPI · Undergraduate Research Assistant, Mini-ROXY','Joined WPI’s Mini-ROXY research team in 2025 and now serve as student research lead at WPI.'),
 ('Jun.–Aug. 2026','NASA Marshall · Former OSTEM intern, ISS EXPRESS Rack Robotics','Designed and fabricated prototype hardware for a rack manipulator and worked on the rack mockup.'),
 ('Jun.–Aug. 2026','NASA Marshall · Former OSTEM intern, Lunar ISRU','Collaborated on regolith-flow testing and vacuum test capability for Mini-ROXY.'),
 ('Jan. 2024–May 2026','WPI · Undergraduate Research Assistant, ISS Solidification','Analyzed black-and-white ISS experiment footage using C++ and OpenCV; exported droplet contours, volume estimates, and fit diagnostics.')]
skills=[
 ('Mechanical CAD and design','Fusion 360; part and assembly modeling; fit and packaging studies; drawings and STEP exchange.'),
 ('Fabrication and prototyping','FDM printing, PLA prototypes, machining and mechanical assembly.'),
 ('Robotics and controls','ROS 2 Jazzy, RViz, Gazebo, Arduino and ESP32; actuator and sensor integration.'),
 ('Analysis and programming','MATLAB modeling, C++ and OpenCV, Python; kinematics, terramechanics estimates and thermal energy balances.'),
 ('Experimental methods','Regolith flow tests, camera-based observation, vacuum testing support and documenting test conditions.'),
 ('Project documentation','Design reviews, decision matrices, weekly reports, test plans and team deliverable coordination.')]
def document_download(slug, root=""):
 return f'{root}assets/documents/yasmine-muniz-diaz-{slug}.pdf'

def document_view(slug, root=""):
 return document_download(slug, root)

def document_download_text(slug, label):
 return '' if slug == 'resume' else f'Download {label} (PDF)'

def background_download_link(slug, title):
 if slug == 'resume':
  return ''
 return f'<p><a href="{e(document_download(slug, "../"))}" target="_blank" rel="noopener">Download {title} (PDF)</a></p>'


home=f'''<main id="main" class="portfolio-home">
<section class="orbit-hero" aria-labelledby="home-title">
<img class="orbit-photo" src="assets/earth-from-orbit.webp" alt="" width="2200" height="1466" fetchpriority="high">
<div class="wrap hero-content"><p class="hero-kicker">WORCESTER POLYTECHNIC INSTITUTE / ROBOTICS &amp; MECHANICAL ENGINEERING</p><h1 id="home-title">Yasmine<br>Muniz-Diaz</h1>
<p>Engineering robotic systems for space exploration</p>
<a class="hero-link" href="#timeline">Explore my research and projects</a></div>
{ORBIT_CREDIT}
</section>
<section class="wrap engineering-story personal-story narrow-content" aria-labelledby="story-title">
<div class="story-copy">
<h2 id="story-title">Research &amp; Engineering Background</h2>
<p>I'm a first-generation college student at Worcester Polytechnic Institute (WPI), double majoring in Robotics Engineering and Mechanical Engineering.</p>
<p>My research focuses on the mechanical design of compact, reconfigurable robotic systems for space. I want to understand how a mechanism can change its configuration to work within tight physical constraints.</p>
<p>At NASA Marshall Space Flight Center, I designed a meter-scale gantry and manipulator for an International Space Station (ISS) EXPRESS Rack mockup. Through a graduate-level independent study at WPI, I'm now redesigning the system to fit inside a single ISS locker, using an articulated arm on a vertical stage with 220 mm of planned travel. This work has shaped my interest in the trade-offs between compactness, reachable workspace, and manipulation capability.</p>
<p>My other research includes experimental testing of lunar regolith flow through mechanical hardware and developing image-processing tools for ISS materials research.</p>
<p>I plan to pursue a PhD investigating how reconfigurable robotic mechanisms can expand workspace and manipulation capabilities within the physical constraints of space exploration.</p>
<section class="faculty-credits" aria-labelledby="faculty-credits-title">
<h3 id="faculty-credits-title">WPI research advisors</h3>
<ul>
<li><a href="{PRAD}">Prof. Pradeep Radhakrishnan</a><span>ISS robotics independent study</span><a class="editorial-link experience-link" href="background/">Experience &amp; education</a></li>
<li><a href="{HYERS}">Prof. Robert W. Hyers</a><span>Mini-ROXY research</span></li>
</ul>
</section>
<section class="huntsville-slideshow" aria-label="Photos from NASA Marshall, WPI, and Panama">
<div class="huntsville-slides">
<figure><img src="assets/personal/lab-portrait.webp" width="2048" height="1365" alt="Yasmine in front of a chamber and optical equipment" loading="lazy"><figcaption>Electrostatic levitation equipment for studying molten alloys at <a href="https://www.nasa.gov/wp-content/uploads/2025/05/g-657270-16-em-materials-levitation.pdf">NASA Marshall’s Materials Levitation Laboratory</a>.</figcaption></figure>
<figure><img src="assets/personal/rover-field-portrait.webp" width="1600" height="1200" alt="Yasmine standing on the outdoor rover test field" loading="lazy"><figcaption>At NASA Marshall’s outdoor rover test field.</figcaption></figure>
<figure><img src="assets/personal/rover-field-visit.webp" width="1600" height="1200" alt="Yasmine standing with two others beside test equipment on the rover field" loading="lazy"><figcaption>At the rover test field with my advisor, Prof. Robert Hyers, and a coworker.</figcaption></figure>
<figure><img src="assets/personal/field-group.webp" width="1100" height="578" alt="Yasmine with three people at an outdoor rover test field" loading="lazy"><figcaption>At the outdoor rover test field at NASA’s Marshall Space Flight Center (MSFC).</figcaption></figure>
<figure><img class="photo-rotate" src="assets/personal/group-through-hatch.webp" width="2048" height="1536" alt="Three people seated side by side, seen through a hatch" loading="lazy"><figcaption>Touring facilities at NASA Marshall Space Flight Center with Prof. Robert Hyers and a fellow researcher, Summer 2026.</figcaption></figure>
<figure><img src="assets/personal/panama-iqp-presentation.webp" width="1600" height="1067" alt="My global project team holding a WPI flag at our final presentation in Panama" loading="lazy"><figcaption>With my global project (IQP) team at our final presentation in Panama, where we presented our work to project sponsors and WPI alumni.</figcaption></figure>
<figure><img src="assets/personal/panama-iqp-fundesteam.webp" width="1600" height="1200" alt="My WPI project team with our FUNDESTEAM collaborators in Panama" loading="lazy"><figcaption>With FUNDESTEAM, our project partner in Panama, where we worked together on an AI assistant for robotics teams.</figcaption></figure>
<figure><img src="assets/personal/astronaut-photo.webp" width="1600" height="1200" alt="Yasmine with Steve Bowen in a blue NASA flight suit" loading="lazy"><figcaption>Dinner with NASA astronaut Steve Bowen and Prof. Hyers’s lab after Bowen’s talk at WPI.</figcaption></figure>
</div>
<div class="slideshow-controls" hidden>
<button type="button" data-step="-1" aria-label="Previous photo"><span aria-hidden="true">‹</span></button>
<span class="slideshow-count" aria-live="off"></span>
<button type="button" data-autoplay aria-label="Pause slideshow"><span aria-hidden="true">Ⅱ</span></button>
<button type="button" data-step="1" aria-label="Next photo"><span aria-hidden="true">›</span></button>
</div>
</section>
<script src="huntsville-slideshow.js?v=5" defer></script>
</div>
<div class="story-photos">
<figure><img src="assets/personal/iss-mockup.webp" width="937" height="1250" alt="Yasmine smiling inside an ISS module mockup" loading="lazy"><figcaption>Inside an ISS mockup.</figcaption></figure>
<figure><img src="assets/personal/payload-operations.webp" width="1100" height="825" alt="Yasmine outside the Huntsville Operations Support Center at NASA Marshall" loading="lazy"><figcaption>Outside the <a href="{NASA_HOSC}">Huntsville Operations Support Center (HOSC)</a> at NASA Marshall.</figcaption></figure>
<section class="story-documents" aria-labelledby="story-documents-title">
<h3 id="story-documents-title">Résumé and CV</h3>
<div>{''.join(f'<div><a href="{e(document_download(slug))}" target="_blank" rel="noopener"><img src="assets/documents/{slug}-preview.webp" width="1224" height="1584" alt="{label}" loading="lazy">{document_download_text(slug, label)}</a><a href="{e(document_view(slug))}" target="_blank" rel="noopener">View {label}</a></div>' for slug,label in (('resume','Résumé'),('cv','CV')))}</div>
<p id="contact" class="story-contact" aria-label="Contact"><a href="mailto:yjmunizdiaz@wpi.edu">Email</a><a href="{LINKEDIN}">LinkedIn</a></p>
</section>
</div>
</section>
{home_timeline()}
</main>'''
background=f'''<main id="main" class="background-page">
<header class="editorial-mast"><div class="wrap"><h1>Background</h1><p>I study Robotics Engineering and Mechanical Engineering at WPI. My experience in mechanism design, fabrication, and experimental research includes a completed summer 2026 internship at NASA Marshall.</p></div>{ORBIT_CREDIT}</header>
<section class="wrap section" id="education" aria-labelledby="education-title">{head('education','WORCESTER POLYTECHNIC INSTITUTE','Education &amp; Experience')}
<div class="profile-columns"><div><h3 class="column-heading">Education</h3>{lines([('Undergraduate studies','Worcester Polytechnic Institute','Bachelor of Science student, double majoring in Robotics Engineering and Mechanical Engineering.'),('Aug. 2026–present','Senior capstone (MQP) · Lunabotics','In-progress senior capstone. I lead deliverables and contribute to the rover’s mobility analysis.'),('Aug.–Oct. 2025','Global project (IQP) · FUNDESTEAM','Helped develop a World Robot Olympiad learning tool for teams in Panama.')])}
<article class="cv-entry" aria-labelledby="selected-coursework-title">
{coursework()}
<h3 id="selected-coursework-title">Selected coursework</h3><p><a href="https://wpi.cleancatalog.net/robotics-engineering">WPI robotics catalog</a></p>
</article>
<p><strong>WPI undergraduate catalog:</strong> <a href="https://wpi.cleancatalog.net/robotics-engineering/robotics-engineering-major">Robotics Engineering major</a> · <a href="https://wpi.cleancatalog.net/mechanical-and-materials-engineering/mechanical-engineering-major">Mechanical Engineering major</a> · <a href="https://wpi.cleancatalog.net/projects-and-research">MQP and IQP</a></p></div>
<div><h3 class="column-heading">Experience</h3>{lines(exp)}
<section id="documents" class="experience-documents" aria-labelledby="documents-title">
<h4 id="documents-title">Résumé and CV</h4>
<div class="profile-documents">
{''.join(f"""<article><h5>{title}</h5>{background_download_link(slug, title)}
<a class="document-preview" href="{e(document_view(slug, ".." + "/"))}" target="_blank" rel="noopener" aria-label="Open {title} PDF"><img src="../assets/documents/{slug}-preview.webp" width="1224" height="1584" loading="lazy" alt="{title} preview, page 1"></a>
<p class="document-preview-label"><a href="{e(document_view(slug, ".." + "/"))}" target="_blank" rel="noopener">View {title}</a></p></article>""" for slug,title in (('resume','Résumé'),('cv','CV')))}
</div>
</section>
</div></div>
</section>
<section class="skills-band section" id="skills" aria-labelledby="skills-title"><div class="wrap">{head('skills','TOOLS &amp; METHODS','Technical Skills')}
<div class="skills-grid">{''.join(f'<article><h3>{e(n)}</h3><p>{e(d)}</p></article>' for n,d in skills)}</div>
<article class="manufacturing-course"><h3><a href="https://wpi.cleancatalog.net/mechanical-and-materials-engineering/me-1800">ME 1800 · Manufacturing Science, Prototyping, and Computer-Controlled Machining</a></h3><p>I learned how to take a part from a CAD model to a machined prototype using CAM and CNC machining. The labs covered how machining settings affect part dimensions and surface finish.</p></article>
<figure class="fabrication-photo"><img src="../assets/project-evidence/cnc-milling.webp" loading="lazy" alt="A CNC mill cutting a metal workpiece"><figcaption>CNC milling for Mini-ROXY during my internship at NASA Marshall Space Flight Center.</figcaption></figure></div></section>
<section class="wrap section" id="interests" aria-labelledby="interests-title">{head('interests','SPACE ROBOTICS','Research Interests')}
<h3 class="column-heading">Testing hardware</h3><p>Workspace and clearance, repeatable deployment, and how contact and environmental conditions change what a mechanism can do.</p>
</section>
<section class="wrap section" id="timeline" aria-labelledby="background-timeline-title"><h2 id="background-timeline-title">Research &amp; Engineering Projects</h2><p><a href="../#timeline">Explore my projects on the homepage</a></p></section>
</main>'''
def snapshot(p, root='../'):
 slug=p['slug']
 if slug in ('panama-iqp','mechatronics','vision-sorting'):
  covers={
   'panama-iqp':EVIDENCE['panama-iqp'][0],
   'mechatronics':('project-evidence/me4322-pmks.webp','PMKS+ six-bar linkage model','Six-bar linkage model showing joint locations and link geometry.',None,None),
   'vision-sorting':('wpi-robotics/sorter-bench.png','OpenManipulator-X bench setup','Experimental setup for vision-guided object sorting.',None,None),
  }
  return evidence_figure(covers[slug],root,f'{root}projects/{slug}/')
 if slug=='mobile-navigation':
  cover=next(item for item in EVIDENCE[slug] if item[0].endswith('/mobile-rviz.webp'))
  return evidence_figure(cover,root,f'{root}projects/{slug}/')
 if slug=='lunabotics':
  return evidence_figure(next(item for item in EVIDENCE[slug] if item[0].endswith('/rover-full-assembly.webp')),root,f'{root}projects/{slug}/')
 if slug=='mini-roxy':
  return evidence_figure(next(item for item in EVIDENCE[slug] if item[0].endswith('/vulcra-chamber.webp')),root,f'{root}projects/{slug}/')
 if slug in EVIDENCE:
  return evidence_figure(EVIDENCE[slug][0],root,f'{root}projects/{slug}/')
 if slug=='solidification':
  asset=f'{root}assets/solidification/processed-test-2'
  return f'<figure class="summary-cad solid-directory-demo"><a href="{root}projects/solidification/"><img src="{asset}.png" loading="lazy" alt="Blue and yellow contrast bands along the rim of a levitated metal sample"></a><figcaption>False-color visualization of local intensity variations in a levitated metal sample, generated using my image-processing pipeline.</figcaption></figure>'
 if slug in MEDIA:return course_thumbnails(slug)
 if p['table']:
  return '<div class="row-table">'+tab(p['table'])+'</div>'
 value=p['preview']
 return f'<div class="row-note"><span>{e(value[0])}</span><p>{e(value[1])}</p></div>'
def display_project_title(p):
 title=e(p['title'])
 if p['slug']=='lunabotics':
  return title.replace('NASA Lunabotics ', 'NASA Lunabotics<br>',1)
 return title
def project_feature(p):
 return f'<article class="project-feature"><div class="project-visual">{snapshot(p)}</div><div class="project-copy"><p class="eyebrow">{e(p["category"])} · {e(p["date"])}</p><h3><a href="{p["slug"]}/">{display_project_title(p)}</a></h3><p>{e(p["summary"])}</p><dl class="overview-meta"><div><dt>Role</dt><dd>{e(p["role"])}</dd></div><div><dt>Status</dt><dd>{e(p["status"])}</dd></div></dl><a class="case-link" href="{p["slug"]}/" aria-label="Read case study: {e(p["title"])}">Read case study</a></div></article>'
REVIEW_NOTES={
 'express-rack':('The locker requirement changed the architecture','A meter-scale gantry could cover the rack but was too wide to stow in a single Middeck Locker. I switched to an articulated arm on a vertical stage with 220 mm of planned travel.'),
 'mini-roxy':('Preliminary findings on regolith flow and clogging','In preliminary runs, the LHS-1 lunar highlands simulant clogged at a 10 mm opening. All the material passed through the 14 mm opening in an initial trial.'),
 'lunabotics':('Modeled traction limitations under conservative soil conditions','At the low end of the BP-1 lunar regolith simulant assumptions (39° friction angle and zero cohesion), modeled traction drops below grade resistance above about 22°. At 30°, even the upper end leaves only about 3.5 N·m per driven wheel before other losses.'),
 'solidification':('Quantitative characterization of levitated metal samples','I developed a computer vision pipeline to extract sample contours, calculate Legendre shape coefficients, estimate sample volume, and evaluate the quality of numerical shape fits.'),
}
CASE_SPACE=json.loads(Path('case-space.json').read_text())

def case_mast(p, photo=None):
 if photo is None:
  photo=CASE_SPACE[p['slug']]
 asset=photo.get('asset') or f'case-space/{photo["file"]}'
 image=f'<img class="orbit-photo" src="../../assets/{e(asset)}" alt="" fetchpriority="high" style="object-position:{e(photo["position"])}">'
 credit=f'<a class="orbit-credit" href="{e(photo["source"])}">{e(photo["credit"])}</a>'
 title=display_project_title(p)
 subtitle=p['summary']
 if p['slug']=='lunabotics':
  subtitle='Mechanical design and terramechanics analysis of a lunar rover mobility system, focusing on wheel geometry, terrain interaction, and traction.'
 if p['slug']=='mini-roxy':
  subtitle='Experimental investigation of lunar regolith flow and material handling for in-situ resource utilization (ISRU), in collaboration with Airbus and NASA Marshall Space Flight Center.'
 if p['slug']=='express-rack':
  subtitle='Design and development of a reconfigurable robotic manipulator for spacecraft operations under constrained stowage and workspace requirements.'
  credit=f'<div class="wrap rack-hero-credit">{credit}</div>'
 return f'<header class="editorial-mast case-space-mast">{image}<div class="wrap"><p class="breadcrumb"><a href="../">All projects</a></p><p class="eyebrow">{e(p["category"])}</p><h1>{title}</h1><p>{e(subtitle)}</p></div>{credit}</header>'

def project_credits(slug):
 if slug=='panama-iqp':
  return '<div class="case-credits"><p><strong>WPI IQP advisors</strong> · <a href="https://www.wpi.edu/people/faculty/gburrier">Prof. Grant Burrier</a> and <a href="https://www.wpi.edu/news/announcements/where-world-are-wpi-students-a-term-26">Prof. Alejandro Manga</a></p><p><strong>Location</strong> · Panama City, Panama</p></div>'
 if slug=='lunabotics':
  return '<div class="case-credits"><p><strong>WPI MQP advisor:</strong> <a href="https://www.wpi.edu/people/faculty/stafford">Professor Kenneth A. Stafford</a></p></div>'
 if slug=='solidification':
  return f'<div class="case-credits"><p><strong>WPI research advisors:</strong> <a href="{HYERS}">Prof. Robert W. Hyers</a> and <a href="{BRACKER}">Prof. Gwendolyn Bracker</a>.</p></div>'
 if slug=='mini-roxy':
  return f'<div class="case-credits"><p><strong>WPI research advisor:</strong> <a href="{HYERS}">Prof. Robert W. Hyers</a></p></div>'
 if slug=='express-rack':
  return f'<div class="case-credits iss-case-credits"><p><strong>WPI independent study advisor:</strong> <a href="{PRAD}">Prof. Pradeep Radhakrishnan</a></p><p>I started this project in June 2026 during my internship at <a href="{NASA_MSFC}">NASA Marshall Space Flight Center (MSFC)</a> and am continuing it through a graduate-level independent study at WPI. I’ve received engineering feedback from mentors at Marshall and <a href="{NASA_JSC}">NASA Johnson Space Center (JSC)</a>.</p></div>'
 return ''

def review_note(slug):
 if slug not in REVIEW_NOTES:
  return ''
 heading,detail=REVIEW_NOTES[slug]
 return f'<section class="review-note"><h2>{e(heading)}</h2><p>{e(detail)}</p></section>'
def tab(t):
 cap,cols,rows=t
 return f'<table><caption>{e(cap)}</caption><thead><tr>'+''.join(f'<th scope="col">{e(x)}</th>' for x in cols)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{e(x)}</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table>'
for p in P:
 slug=p['slug']
 if slug in ('differential-drive','mavac'): continue
 aside=''.join(evidence_figure(item,'../../') for item in EVIDENCE.get(slug,()))
 if slug=='lunabotics':
  rover,sketch,exploded,assembled,geometry,*simulations=EVIDENCE[slug]
  wheel_grid='<div class="case-media-grid rover-wheel-sequence">'+''.join(evidence_figure(item,'../../') for item in (sketch,geometry,assembled,exploded))+'</div>'
  simulations_html=''.join(evidence_figure(item,'../../').replace('</figcaption>',f' <a href="../../assets/project-evidence/{e(item[3])}">Open full-size video</a></figcaption>') for item in simulations).replace('<video controls playsinline preload="none"', '<video autoplay muted loop playsinline controls preload="metadata"')
  torque_plot=('project-evidence/rover-torque-vs-slope.png','Modeled grade torque and BP-1 traction limit versus slope','Assumes two driven front wheels and normal load split evenly across all four wheels under Earth gravity. The band is a Mohr–Coulomb traction-limit sensitivity range across BP-1 soil properties. The traction-limit model does not explicitly simulate wheel slip.',None,None)
  rover_sections={
   'Mobility design constraints':tab(p['table'])+evidence_figure(rover,'../../'),
   'Mechanical design and development':f'<div id="wheel-design">{wheel_grid}</div>',
   'Terramechanics modeling':f'<div class="rover-simulations">{simulations_html}</div>',
   'Preliminary analytical results':evidence_figure(torque_plot,'../../'),
  }
  aside=''
 if slug=='vision-sorting':
  demos=[
   ('project-evidence/vision-sorting-demo.webp','OpenManipulator-X color-sorting demonstration','Team demonstration of the OpenManipulator-X transferring colored balls into bins.', 'vision-sorting-demo.mp4',None),
   ('project-evidence/vision-sorting-bench-motion.webp','OpenManipulator-X bench motion','Manipulator motion over the checkerboard workspace during bench testing.', 'vision-sorting-bench-motion.mp4',None),
  ]
  aside=''.join(evidence_figure(item,'../../').replace('</figcaption>',f' <a href="../../assets/project-evidence/{e(item[3])}">Open full-size video</a></figcaption>') for item in demos)
  aside=aside.replace('<video controls playsinline preload="none"', '<video controls autoplay muted loop playsinline preload="metadata"')
 if slug=='panama-iqp':
  aside=f'<article class="iqp-report"><h3>Bridging Educational Gaps in Panamá: AI-Powered Coach for World Robot Olympiad</h3><p>WPI Interactive Qualifying Project · October 10, 2025</p><p><a href="../../assets/reports/fundesteam-final-report.pdf">Read the final project report (PDF)</a></p></article>'
 if slug=='romi-sensing':
  aside=''.join(evidence_figure(item,'../../').replace('</figcaption>',f' <a href="../../assets/project-evidence/{e(item[3])}">Open full-size video</a></figcaption>') for item in EVIDENCE[slug])
  aside=aside.replace('<video controls playsinline preload="none"', '<video controls autoplay muted loop playsinline preload="metadata"')
 if slug=='mobile-navigation':
  figures=[]
  for item in EVIDENCE[slug]:
   src, _, _, clip, _ = item
   path = f'project-evidence/{clip}' if clip else src
   label = 'Open full-size video' if clip else 'Open full-size image'
   figure=evidence_figure(item,'../../')
   figures.append(figure.replace('</figcaption>',f' <a href="../../assets/{e(path)}">{label}</a></figcaption>'))
  aside=''.join(figures)
  aside=aside.replace('<video controls playsinline preload="none"', '<video controls autoplay muted loop playsinline preload="metadata"')
  aside+=f'<div class="notice"><a href="{NAV_CATALOG}">WPI undergraduate catalog: RBE 3002 Unified Robotics IV: Navigation</a></div>'
 if slug=='mechatronics':
  linkage=''.join(evidence_figure(item,'../../') for item in EVIDENCE[slug][:-1])
  torque=evidence_figure(EVIDENCE[slug][-1],'../../')
  teardown=''.join(evidence_figure(item,'../../') for item in MECH_LAB)
  aside=f'<section class="notice" aria-labelledby="me4322-linkage-title"><h3 id="me4322-linkage-title">Six-bar linkage analysis</h3><div class="case-media-grid">{linkage}</div><div class="mechatronics-torque">{torque}</div></section>'
  aside+=f'<section class="notice" id="pencil-sharpener-evidence" aria-labelledby="me4322-sharpener-title"><h3 id="me4322-sharpener-title">Pencil sharpener teardown</h3><p>Teardown photos, section drawings, and gear-train CAD.</p><div class="case-media-grid">{teardown}</div></section>'
  aside+=f'<div class="notice"><a href="{MECH_CATALOG}">WPI undergraduate catalog: RBE 4322 / ME 4322</a></div>'
 if slug=='mini-roxy':
  chamber,fixture,pile,cad,laser=EVIDENCE[slug]
  def roxy_pair(*items):
   return '<div class="case-media-grid roxy-media">'+''.join(evidence_figure(item,'../../') for item in items)+'</div>'
  laser_figure=evidence_figure(laser,'../../').replace('<video controls playsinline preload="none"', '<video autoplay muted loop playsinline controls preload="metadata"')
  roxy_sections={
   'Experimental hardware development: VULCRA':roxy_pair(cad,chamber),
   'Experimental methodology':roxy_pair(fixture,pile),
   'Material characterization':laser_figure,
   'Preliminary experimental results':'<p><strong>LHS-1 lunar highlands simulant</strong></p><ul class="roxy-results"><li><strong>10 mm opening:</strong> The funnel clogged after less than 25% of the material had passed through, based on a visual estimate.</li><li><strong>14 mm opening:</strong> All the material passed through in an initial trial.</li></ul>',
  }
  aside=f'''<article class="notice paper-reference" id="airbus-white-paper">
   <img src="../../assets/project-evidence/mini-roxy-white-paper.webp" width="637" height="900" loading="lazy" alt="Cover of the Airbus Mini-ROXY white paper">
   <div><h3>Mini-ROXY: The next step towards an efficient method for oxygen extraction from regolith</h3>
   <p>Airbus white paper, Issue 1, December 2023. Seidel et al., including Robert W. Hyers.</p>
   <p><a href="{ROXY_PDF}">Read the white paper (PDF)</a></p></div>
   </article>'''
 if p['table'] and slug!='lunabotics': aside+=f'<section class="notice">{tab(p["table"])}</section>'
 if slug=='express-rack':
  baseline=('project-evidence/iss-cartesian-simulation.jpg','Earlier Cartesian gantry simulation in RViz','The ROS 2 simulation shows the gantry moving to a stored rack target and returning home.', 'iss-cartesian-simulation.mp4',None)
  gantry=('project-evidence/iss-cartesian-simulation.jpg','Earlier Cartesian gantry in RViz','Earlier design: meter-scale gantry spanning the rack.',None,None)
  arm=('project-evidence/iss-arm-full-rack.webp','Full-rack CAD with articulated arm placements','Current concept: articulated arm on a vertical stage with 220 mm of planned travel.',None,None)
  details=(
   ('project-evidence/iss-arm-upper-controls.webp','Upper rack CAD detail','Modeled arm poses near upper switches and pushbuttons.',None,None),
   ('project-evidence/iss-arm-lower-controls.webp','Lower rack CAD detail','Modeled arm poses near lower controls and storage modules.',None,None),
   ('project-evidence/iss-articulated-arm-closeup.webp','CAD close-up of the articulated arm','Articulated arm close-up showing the servo joints, linkages, and carriage mount.',None,None),
  )
  comparison='<div class="case-media-grid rack-comparison">'+''.join(evidence_figure(item,'../../') for item in (gantry,arm))+'</div>'
  comparison+='<p>The transition from a Cartesian gantry to an articulated manipulator was driven by the requirement to stow the system inside a single ISS Middeck Locker. The redesigned architecture combines a compact vertical stage with revolute joints to balance stowed volume, reachable workspace, and end-effector accessibility.</p>'
  lead_arm=evidence_figure((details[0][0],'Current articulated arm CAD','Current articulated-arm CAD at the upper EXPRESS Rack controls.',None,None),'../../')
  aside='<div class="case-media-grid">'+''.join(evidence_figure(item,'../../') for item in details[1:])+'</div>'+aside
  aside+='''<section class="notice rack-archive"><h3>EXPRESS Rack design references</h3>
   <p>The flight-rack layout informed the arrangement of lockers, drawer openings, and controls on my mockup.</p>
   <ul>
    <li><a href="https://ntrs.nasa.gov/api/citations/20140011706/downloads/20140011706.pdf#page=5">NASA’s labeled front view and 8/2 rack layout (PDF)</a></li>
    <li><a href="https://ntrs.nasa.gov/api/citations/20000120038/downloads/20000120038.pdf#page=130">NASA’s isometric view and structural provisions, figures 4.2-3 and 4.2-4 (PDF)</a></li>
   </ul></section>'''
  simulation=evidence_figure(baseline,'../../').replace('<video controls playsinline preload="none"', '<video id="iss-simulation-video" autoplay muted loop playsinline controls preload="auto"')
  simulation=simulation.replace('<source src=', '<source data-src=',1).replace('</video>', '</video><noscript><a href="../../assets/project-evidence/iss-cartesian-simulation.mp4">Open the simulation video</a></noscript>',1)
  aside='<div class="iss-simulation-evidence" id="cartesian-simulation">'+simulation+'</div><script src="../../iss-simulation.js" defer></script>'+aside
 if slug=='lunabotics': aside+=f'<div class="notice"><a href="{MQP}">About the WPI MQP program</a> · <a href="{NASA_LUNABOTICS}">NASA Lunabotics Challenge</a> · <a href="https://ntrs.nasa.gov/api/citations/20240011783/downloads/Lunar_Regolith_Simulant_Users_Guide_Rev_A_28OCT.pdf#page=59">NASA Lunar Regolith Simulant User’s Guide (BP-1 shear properties)</a></div>'
 if slug=='fruit-picker':
  aside=''.join(course_media_item(item) for item in MEDIA[slug][2:4])
  aside=aside.replace('<video controls playsinline preload="none"', '<video controls autoplay muted loop playsinline preload="metadata"')
 if slug in MEDIA and slug not in ('vision-sorting','warehouse','fruit-picker'): aside+=''.join(course_media_item(x) for x in MEDIA[slug] if not x[3])
 if slug=='solidification': aside=solid_demonstrations()
 if not aside: aside='<div class="notice"><a href="../../background/#timeline">Back to project timeline</a></div>'
 refs={'Pencil sharpener teardown':'<p class="case-reference"><a href="#pencil-sharpener-evidence">See the teardown photos and drawings</a></p>',('lunabotics','Project motivation'):f'<p class="case-reference"><a href="{NASA_LUNABOTICS}">NASA Lunabotics Challenge</a> · <a href="{LUNABOTICS_RULES}">Competition guidebook (PDF)</a></p>'}
 if slug=='warehouse':
  aside='<p><a href="https://wpi.cleancatalog.net/robotics-engineering/rbe-2001">WPI RBE 2001 · Unified Robotics I: Mechanical Applications in Robotics</a></p>'
 def section_content(h):
  if slug=='fruit-picker' and h=='Project overview':
   return '''<figure class="pio-assembly">
     <div class="pio-photo">
      <img src="../../assets/wpi-robotics/pio-team-assembly.png" width="524" height="476" alt="Side view of the complete PiO robot">
      <span style="--x:53%;--y:32%" aria-hidden="true">1</span>
      <span style="--x:39%;--y:24%" aria-hidden="true">2</span>
      <span style="--x:78%;--y:43%" aria-hidden="true">3</span>
      <span style="--x:17%;--y:34%" aria-hidden="true">4</span>
      <span style="--x:48%;--y:58%" aria-hidden="true">5</span>
     </div>
     <figcaption><ol><li>Harvesting claw</li><li>Manipulator arm</li><li>Collection bucket</li><li>Arm actuation joint</li><li>Mobile chassis</li></ol></figcaption>
    </figure>'''
  if slug=='warehouse' and h=='Mechanism design':
   figures=[
    ('project-evidence/warehouse-prototype.jpg','Physical warehouse prototype','Mobile platform and linkage assembly.'),
    ('wpi-robotics/warehouse-labeled-mechanism.png','Color-labeled CAD of the five-bar mechanism, pantograph, drives, and gripper','Green shows the five-bar positioning linkage, orange the pantograph, yellow the gripper, and blue and red the geared drives.'),
   ]
   media=''.join(evidence_figure((asset,title,caption,None,None),'../../').replace('</figcaption>',f' <a href="../../assets/{asset}">Open full-size image</a></figcaption>') for asset,title,caption in figures)
   return f'<div class="machining-grid">{media}</div>'
  if slug=='warehouse' and h=='Mechanical design and development':
   asset='wpi-robotics/warehouse-report-fea.png'
   figure=evidence_figure((asset,'Von Mises stress plot of the linkage','Static SolidWorks plot of von Mises stress under the modeled compressive load.',None,None),'../../')
   return figure.replace('</figcaption>',f' <a href="../../assets/{asset}">Open full-size image</a></figcaption>')
  if slug=='romi-sensing' and h=='Sensor calibration and perception':
   return '<figure class="romi-functions"><ol class="solid-workflow"><li>Sensor measurements and visual target detection</li><li>Embedded C++ behavior control</li><li>Navigation, motion, and payload handling</li></ol><figcaption>Conceptual overview of sensing and control functions across the project.</figcaption></figure>'
  if slug=='vision-sorting':
   if h=='Software development and integration':
    return f'<div class="vision-bench">{course_media_item(MEDIA[slug][0])}</div>'
   if h=='System methodology':
    workflow='<ol class="solid-workflow vision-workflow" aria-label="Vision-guided sorting workflow"><li>Camera calibration</li><li>Color segmentation</li><li>Coordinate transformation</li><li>Inverse kinematics</li><li>Trajectory planning and execution</li></ol>'
    figures=''.join(course_media_item(item,caption_title=item[0]!='sorter-calibration') for item in reversed(MEDIA[slug][1:]))
    return f'{workflow}<div class="case-media-grid vision-method-media">{figures}</div>'
  if slug=='solidification' and h=='Intensity and contrast analysis':
   return '<ol class="solid-workflow" aria-label="Exploratory intensity analysis workflow"><li>Mask the sample interior</li><li>Smooth and compare local intensity</li><li>Filter isolated detections</li><li>Render contrast bands</li></ol>'
  if slug=='solidification' and h=='Quantitative shape analysis':
   return '<ol class="solid-workflow" aria-label="Quantitative shape characterization workflow"><li>Grayscale experimental footage</li><li>Sample boundary extraction</li><li>Legendre shape fitting</li><li>Volume and fit-quality estimates</li></ol>'
  if slug=='lunabotics':
   return rover_sections.get(h,refs.get((slug,h),''))
  if slug=='express-rack':
   return rack_sections.get(h, '')
  if slug=='mini-roxy':
   return roxy_sections.get(h, '')
  return refs.get((slug,h),refs.get(h,''))
 blocks=''
 closing_blocks=''
 project_blocks=p['blocks']
 if slug=='express-rack':
  rack_sections={
   'Research Motivation':lead_arm,
   'Design Evolution':comparison,
   'Mechanical Design and Development':'<p>I am continuing this work through a graduate-level independent study at WPI under Professor Pradeep Radhakrishnan, focusing on robotic mechanism design, kinematic modeling, and the trade-offs between compact stowage and manipulation capabilities.</p>',
   'Planned experimental validation':'<ul><li>Stowage and deployment within a single ISS Middeck Locker, including closed-door clearance with cables installed</li><li>Reachable workspace and end-effector positioning across the front panel</li><li>Operation of pushbuttons and switches, and 12.7 mm insertion at a sample-bin opening</li><li>Tool changes between interchangeable end-effectors</li><li>Repeatability of deployment and positioning</li></ul>',
  }
 def render_block(h,t):
  heading=e(h)
  body=e(t)
  if slug=='mobile-navigation' and h=='Technical insights':
   body=body.replace('from odom to base_link and from map to odom','from <code>odom</code> to <code>base_link</code> and from <code>map</code> to <code>odom</code>')
  paragraph=f'<p>{body}</p>'
  media=section_content(h)
  anchor={'How I filtered the images':' id="image-filter"','Experimental methodology':' id="raft-at-marshall"'}.get(h,'')
  if slug=='warehouse' and h=='Mechanical design and development':
   paragraph=paragraph.replace('reference ABS grade','<a href="https://plastore.it/cgi2018/file818/4566_abs%20terluran%20gp22.pdf">reference ABS grade</a>')
  if slug=='warehouse' and h=='Mechanism design':
   anchor=' id="mechanism-design"'
  if slug=='panama-iqp':
   if h=='Project objective':
    photos=''.join(evidence_figure(item,'../../') for item in EVIDENCE[slug][:2])
    photo=evidence_figure(('project-evidence/panama-competition-robot.webp','Robot on a competition mat','Reference photograph of a 2018 World Robot Olympiad competition robot and field by Sakristiano.',None,None),'../../')
    photo=photo.replace('</figcaption>',' <a href="https://commons.wikimedia.org/wiki/File:WRO_seizoen_2018_wedstrijdrobot.jpg">Wikimedia Commons</a> · <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>.</figcaption>')
    return f'<section><h2>{heading}</h2>{paragraph}<div class="iqp-pair">{photo}<p>We also took part in a simulated WRO activity with FUNDESTEAM to understand how students design and program their robots. We used that exercise to inform the prototype requirements. We also interviewed four people: two university professors and two FUNDESTEAM staff members.</p></div><div class="iqp-pair iqp-team">{photos}</div></section>'
   if h=='Development and individual contributions':
    _, title, caption, clip, credit=EVIDENCE[slug][2]
    image=evidence_figure(('project-evidence/fundesteam-exchange.jpg',title,caption,clip,credit),'../../','../../assets/project-evidence/fundesteam-tutor.jpg')
    image=image.replace('</figcaption>',' <a href="../../assets/project-evidence/fundesteam-tutor.jpg">Open full-size screenshot</a></figcaption>')
    return f'<section id="project-development"><h2>{heading}</h2><div class="iqp-development"><div>{paragraph}<p>Our team built a web application designed to minimize implementation costs. It used React, TypeScript, and Vite on the frontend, Python Flask on the backend, and GPT-5 Nano. The assistant classified questions and used category-specific prompts to provide structured guidance. The web-based interface was designed for access through computer and mobile browsers without requiring software installation.</p></div>{image}</div></section>'
  if slug=='vision-sorting' and h=='Experimental results and limitations':
   metric='<p><strong>0.45 px</strong> Mean intrinsic camera reprojection error. It measures agreement between the camera model and calibration images. Overall robot positioning and grasping accuracy require separate measurements.</p>'
   return f'<section><h2>{heading}</h2>{metric}{paragraph}</section>'
  if slug=='mini-roxy':
   if h=='Preliminary experimental results':
    return f'<section><h2>{heading}</h2>{media}{paragraph}</section>'
   if h=='Material characterization':
    return f'<section><h2>{heading}</h2><div class="roxy-scan">{media}{paragraph}</div></section>'
  return f'<section{anchor}><h2>{heading}</h2>{paragraph}{media}</section>'
 def render_blocks(items):
  return ''.join(render_block(h,t) for h,t in items)
 if slug=='express-rack':
  project_blocks, tail=project_blocks[:-2],project_blocks[-2:]
  closing_blocks=f'<div class="case-content">{render_blocks(tail)}</div>'
 if slug=='vision-sorting':
  project_blocks, tail=project_blocks[:-1],project_blocks[-1:]
  course_ref='<p class="case-reference"><a href="https://www.wpi.edu/academics/calendar-courses/course-descriptions/107406/robotics-engineering">WPI RBE 3001 · Unified Robotics III: Manipulation</a></p>'
  closing_blocks=f'<div class="case-content">{render_blocks(tail)}{course_ref}</div>'
 if slug=='romi-sensing':
  project_blocks, tail=project_blocks[:-1],project_blocks[-1:]
  course_ref=f'<p class="case-reference"><a href="{SENSING_CATALOG}">WPI undergraduate catalog: RBE 2002 Unified Robotics II</a></p>'
  closing_blocks=f'<div class="case-content">{render_blocks(tail)}{course_ref}</div>'
 if slug=='fruit-picker':
  project_blocks, tail=project_blocks[:-2],project_blocks[-2:]
  closing_blocks=f'<div class="case-content">{render_blocks(tail)}</div>'
 blocks=render_blocks(project_blocks)
 evidence_jump='<a class="case-evidence-link" href="#project-evidence">View project evidence</a>' if slug in EVIDENCE or slug in MEDIA or slug=='solidification' else ''
 evidence_heading='Project evidence' if slug in EVIDENCE or slug in MEDIA or p['table'] else 'Project links'
 if slug=='lunabotics': evidence_heading='Project references'
 if slug=='express-rack': evidence_heading='Prototypes and Simulations'
 if slug=='mini-roxy': evidence_heading='Project references'
 if slug=='solidification': evidence_heading='Processing demonstrations'
 if slug=='panama-iqp':
  evidence_heading='Project references'
  evidence_jump='<a class="case-evidence-link" href="#project-development">Explore project development</a>'
 if slug=='fruit-picker':
  evidence_heading='Hardware demonstrations'
  evidence_jump='<a class="case-evidence-link" href="#project-evidence">Watch the test clips</a>'
 if slug=='warehouse':
  evidence_heading='Course reference'
  evidence_jump='<a class="case-evidence-link" href="#mechanism-design">Explore design and prototype demonstrations</a>'
 if slug=='romi-sensing': evidence_heading='Hardware demonstrations'
 if slug=='vision-sorting': evidence_heading='Experimental demonstrations'
 if slug=='mobile-navigation': evidence_heading='Simulation demonstrations'
 reading_class='case-reading wide-case-reading' if slug in ('mini-roxy','mechatronics','express-rack','mobile-navigation') else 'case-reading'
 when=f'<div><dt>When</dt><dd>{e(p["date"])}</dd></div>' if p['date'] else ''
 html=f'''<main id="main" class="case editorial-case case-{slug}">{case_mast(p)}<div class="wrap case-shell"><section class="case-head" aria-label="Project overview"><dl class="info">{when}<div><dt>Role</dt><dd>{e(p["role"])}</dd></div><div><dt>Status</dt><dd>{e(p["status"])}</dd></div></dl>{project_credits(slug)}{review_note(slug)}{evidence_jump}</section><div class="{reading_class}"><div class="case-content">{blocks}</div><section id="project-evidence" aria-labelledby="evidence-title"><h2 id="evidence-title">{evidence_heading}</h2><div class="evidence-items">{aside}</div></section>{closing_blocks}</div></div></main>'''
 if slug=='mini-roxy':
  html=html.replace('href="#project-evidence">View project evidence', 'href="#raft-at-marshall">See the experimental methods',1)
 if slug=='express-rack':
  html=html.replace('href="#project-evidence">View project evidence</a>', 'href="#project-evidence">See prototypes and simulations</a>',1)
 if slug=='lunabotics':
  html=html.replace('href="#project-evidence">View project evidence</a>', 'href="#wheel-design">Explore wheel design and simulations</a>',1)
 if slug=='vision-sorting':
  html=html.replace('View project evidence</a>', 'Watch the robot sort</a>',1)
 if slug=='romi-sensing':
  html=html.replace('View project evidence</a>', 'Watch the Romi demos</a>',1)
 if slug=='mobile-navigation':
  html=html.replace('View project evidence</a>', 'View simulation demonstrations</a>',1)
 if slug=='solidification':
  html=html.replace('View project evidence</a>', 'Explore processing demonstrations</a>',1)
 path=OUT/'projects'/slug;path.mkdir(parents=True,exist_ok=True);(path/'index.html').write_text(page(p['title'],html,'../../'),encoding='utf-8')

assert set(CASE_SPACE)==set(by_slug)
assert len({photo['file'] for photo in CASE_SPACE.values()})==len(by_slug)
assert all((OUT/'assets'/'case-space'/photo['file']).is_file() for photo in CASE_SPACE.values())
assert set(ACTIVE).isdisjoint(PROJECT_END) and set(ACTIVE)|set(PROJECT_END)==set(by_slug)
research_slugs=('express-rack','mini-roxy','lunabotics','solidification')
research_cards=''.join(project_feature(by_slug[slug]) for slug in research_slugs)
course_slugs=sorted((slug for slug in by_slug if slug not in (*research_slugs,'differential-drive','mavac')),key=project_date_key,reverse=True)
def course_card(p):
 date=f' · {e(p["date"])}' if p['date'] else ''
 return f'<article><p class="eyebrow">{e(p["category"])}{date}</p><h3><a href="{p["slug"]}/">{e(p["title"])}</a></h3><p>{e(p["summary"])}</p>{snapshot(p)}</article>'
machining_title='CNC Machining and Prototyping'
machining_summary='Used CAM simulation to review CNC toolpaths and machined parts with pockets, cutouts, and drilled holes.'
machining_media=(
 ('milling-simulation.webp','Mastercam milling toolpath verification.'),
 ('mill-setup.webp','CNC milling setup and workholding.'),
 ('milled-part-in-vise.webp','Machined component before removal from the vise.'),
 ('finished-part.webp','Finished component with milled pockets, through-cutouts, and drilled holes.'),
)
machining_cover=evidence_figure(('me1800/finished-part.webp','Finished CNC-machined part','Machined component demonstrating milling and through-cut features.',None,None),'../','cnc-machining/')
machining_card=f'<article><p class="eyebrow">ME 1800 · Course Project · Aug.–Oct. 2026</p><h3><a href="cnc-machining/">{machining_title}</a></h3><p>{machining_summary}</p>{machining_cover}</article>'
course_cards=course_card(by_slug[course_slugs[0]])+machining_card+''.join(course_card(by_slug[slug]) for slug in course_slugs[1:])
def machining_image(asset, title, caption):
 figure=evidence_figure((asset,title,caption,None,None),'../../')
 return figure.replace('</figcaption>',f' <a href="../../assets/{e(asset)}">Open full-size image</a></figcaption>')

machining_gallery=''.join(machining_image(f'me1800/{file}',caption,caption) for file,caption in machining_media)
machining_hero=case_mast(
 {'slug':'cnc-machining','title':machining_title,'category':'ME 1800 · Course Project',
  'summary':'Computer-aided manufacturing, toolpath verification in Mastercam, and CNC machining of mechanical components.'},
 {'asset':'case-space/marshall-ring-milling.webp','position':'50% 57%',
  'source':'https://www.nasa.gov/image-article/state-of-art-milling-marshall/',
  'credit':'Reference photograph of aluminum ring milling · NASA Marshall Space Flight Center'},
)
machining_case=f"""<main id="main" class="case editorial-case case-cnc-machining">
 {machining_hero}
 <div class="wrap case-shell">
  <section class="case-head" aria-label="Project overview">
   <dl class="info"><div><dt>When</dt><dd>Aug.–Oct. 2026</dd></div><div><dt>Role</dt><dd>CAM simulation and CNC machining</dd></div><div><dt>Status</dt><dd>Coursework completed</dd></div></dl>
   <a class="case-evidence-link" href="#manufacturing-demonstrations">Explore manufacturing demonstrations</a>
  </section>
  <div class="case-reading">
   <div class="case-content">
    <section id="manufacturing-demonstrations">
     <h2>Manufacturing process</h2>
     <p>In WPI’s ME 1800, I used Mastercam to simulate and verify milling toolpaths before fabricating a mechanical component. I secured the stock in a vise and used the CNC mill to make pockets, through-cutouts, and drilled holes.</p>
     <div class="machining-grid">{machining_gallery}</div>
    </section>
    <section>
     <h2>Lathe toolpath simulation</h2>
     <div class="machining-grid machining-turning">
      <figure class="evidence-figure">
       <video controls autoplay muted loop playsinline preload="metadata" aria-label="Lathe turning toolpath simulation"><source src="../../assets/me1800/toolpath-simulation.mp4" type="video/mp4"></video>
       <figcaption><a href="../../assets/me1800/toolpath-simulation.mp4">Open full-size video</a></figcaption>
      </figure>
      <p>In a separate Mastercam exercise, I simulated the lathe toolpath to check the cutting sequence and see how each pass removed material from the stock.</p>
     </div>
    </section>
    <section>
     <h2>Manufacturing experience at NASA Marshall</h2>
     <div class="machining-grid machining-nasa">
      {machining_image('project-evidence/cnc-milling.webp','Mini-ROXY hardware during CNC machining','Machining Mini-ROXY test hardware at NASA Marshall.')}
      <div><p>During my internship at NASA Marshall Space Flight Center, I machined hardware for the Mini-ROXY regolith-flow research project.</p>
      <p><a href="../mini-roxy/">Related project · Mini-ROXY Regolith Flow</a></p></div>
     </div>
    </section>
    <section>
     <h2>Engineering applications</h2>
     <p>These experiences strengthened my understanding of design for manufacturing, particularly how tool accessibility, workholding, and component geometry influence fabrication. I apply these considerations when designing mechanical components and robotic prototypes.</p>
     <p class="case-reference"><a href="https://www.wpi.edu/academics/departments/mechanical-materials-engineering/courses">WPI ME 1800 course description</a></p>
    </section>
   </div>
  </div>
 </div>
</main>"""
machining_path=OUT/'projects'/'cnc-machining'
machining_path.mkdir(parents=True,exist_ok=True)
(machining_path/'index.html').write_text(page(machining_title,machining_case,'../../'),encoding='utf-8')
project_def document_download_text(slug, label):
 return '' if slug == 'resume' else f'Download {label} (PDF)'

def background_download_link(slug, title):
 if slug == 'resume':
  return ''
 return f'<p><a href="{e(document_download(slug, "../"))}" target="_blank" rel="noopener">Download {title} (PDF)</a></p>'


home=f'''<main id="main" class="project-browser"><header class="editorial-mast projects-mast"><img class="orbit-photo" src="../assets/iss-flyaround.webp" alt="" width="1920" height="1173" fetchpriority="high"><div class="wrap"><h1>Engineering Case Studies</h1><p>Robotics, mechanical design, and experimental research.</p></div><a class="orbit-credit" href="{NASA_GALLERY}">ISS flyaround · Thomas Pesquet / ESA, via NASA</a></header><div class="wrap project-directory"><section aria-labelledby="project-research-title"><h2 id="project-research-title">Research</h2><div class="project-list">{research_cards}</div></section><section aria-labelledby="project-course-title"><h2 id="project-course-title">Coursework and Projects</h2><div class="course-project-cards course-overview-grid">{course_cards}</div></section></div></main>'''
(OUT/'index.html').write_text(page('Engineering Portfolio',home),encoding='utf-8')
(OUT/'projects'/'index.html').write_text(page('Engineering Case Studies',project_home,'../'),encoding='utf-8')
(OUT/'background').mkdir(exist_ok=True)
(OUT/'background'/'index.html').write_text(page('Background',background,'../'),encoding='utf-8')
