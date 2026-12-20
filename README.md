# Computational design

A collection of parametric models, Python geometry exercises, and fabrication studies made with Rhino and Grasshopper.

![Final project rendering](Final%20result.png)

## Explore the designs

| Study | Source files | Preview |
| --- | --- | --- |
| Final project | [Rhino model](Final%20Project.3dm) · [Grasshopper definition](Final%20Project.gh) | [Simulation](5-Simulation.gif) · [3D print](4-3dprint.png) |
| Bioluminescent Mushroom | [Light sculpture model](Bioluminescent_Mushroom/Light_Sculpture_MUSH.3dm) · [Definition](Bioluminescent_Mushroom/Light_Sculpture_final.gh) | [Concept](Bioluminescent_Mushroom/1-Concept.png) · [Result](Bioluminescent_Mushroom/4-Result.png) |
| Assignment 5 | [Model, definition, and Python scripts](dolha_darius-ma_5/) | [Design](dolha_darius-ma_5/design_picture.png) |
| Assignment 10 | [Python and Grasshopper files](dolha_darius_ma-10/) | [PDF](dolha_darius_ma-10/dolha_darius-ma_10.pdf) |

## Open a model

1. Download the repository so the models and definitions stay together.
2. Open the corresponding `.3dm` in Rhino. Run the `Grasshopper` command and open the matching `.gh` file.
3. Inspect the inputs before adjusting parameters. If a geometry reference is missing, reconnect it to the relevant object in the Rhino model.

Scripts such as [custom_design.py](dolha_darius-ma_5/custom_design.py) import `Rhino.Geometry` and need a Rhino-compatible Python environment. The linked images and animations can be viewed directly on GitHub.

## Experiment with the ribbon geometry

Open [the ribbon script](dolha_darius-ma_5/custom_design.py) in a Grasshopper Python component with outputs `a` and `b`. The defaults generate 24 curves with 52 points each. Compare the interpolated curves on `a` with the straight segments on `b`. Change `twist_factor` from 2 to 4 to double the number of oscillations while keeping the height fixed.
