# Mathematics of Navigation — Calculus II Project

An independent, from-scratch educational project connecting Calculus II with practical navigation.

> **Important:** This is an original portfolio project created without the missing course brief or original project files. It is not a reconstruction of your instructor's exact assignment. Confirm your course's required topics and assumptions before submitting it for assessment.

## Project idea

A vessel travels along a planned route while its speed and heading may vary with time. The project models the journey using parametric/vector-valued functions and uses integration to recover position from velocity. It also calculates distance travelled (arc length), estimates turning behaviour (curvature), and compares a numerical route calculation with a simple analytic case.

## Calculus II concepts demonstrated

1. **Definite integrals:** displacement is the integral of velocity.
2. **Parametric/vector-valued curves:** the vessel's position is represented by \(x(t), y(t)\).
3. **Arc length:** total distance is calculated from the speed along the path.
4. **Numerical integration:** the trapezoidal rule approximates accumulated displacement and distance.
5. **Taylor series:** a short optional example approximates a trigonometric heading function near a chosen time.

## Folder structure

```text
Calculus_II_Mathematics_of_Navigation/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── navigation.py
│   └── demo.py
├── notebooks/
│   └── Mathematics_of_Navigation.ipynb
├── tests/
│   └── test_navigation.py
└── data/
    └── sample_route.csv
```

## Coordinate and unit conventions

- `x` is eastward distance in nautical miles (NM).
- `y` is northward distance in NM.
- Time is measured in hours.
- Speed is in knots (NM/hour).
- Heading is measured clockwise from north, in degrees.
- Thus, for speed \(v\) and heading \(\theta\):
  - east velocity: \(v_x = v\sin(\theta)\)
  - north velocity: \(v_y = v\cos(\theta)\)

This is a local, flat-Earth approximation intended for a short illustrative route. It is not a chart-navigation or safety tool. Real navigation requires geodesic calculations, validated charts, weather/current data, and qualified procedures.

## Run the project

Python 3.10 or later is recommended.

```bash
python -m pip install -r requirements.txt
python src/demo.py
```

To run tests:

```bash
python -m unittest discover -s tests -v
```

To use the notebook:

```bash
jupyter notebook notebooks/Mathematics_of_Navigation.ipynb
```

## Sample scenario

A vessel follows a smoothly changing heading while maintaining a constant speed. The program numerically integrates the eastward and northward velocity components to estimate its final position, then integrates the speed along the path to estimate total distance travelled.

The sample route is illustrative, not real-world route guidance.

## Possible extensions

- Add a time-varying speed function.
- Model ocean current as an additional velocity vector.
- Compare left- and right-turning routes.
- Add a spherical-Earth / great-circle model.
- Compare trapezoidal integration with Simpson's rule.
- Plot the route and annotate the final displacement vector.

## Academic integrity

This repository is a learning/portfolio implementation. If you use it for a course, adapt it to your instructor's rubric, understand every formula, cite any external material you add, and disclose that the implementation was developed independently.
