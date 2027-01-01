\# Zone Alert



A webcam safety alarm that detects when any part of a person enters a restricted zone.



\## Why I built it

Construction sites have danger areas that people walk into by mistake. I wanted to see if an ordinary camera could warn them in time.



\## How it works

1\. YOLO pose finds up to 17 body points on each person

2\. The code checks if any point is inside the zone

3\. After 5 frames in a row, it shows an alert and plays a sound



\## Run it (Windows)

```

python -m venv .venv

.venv\\Scripts\\activate

pip install -r requirements.txt

python zone\_alert.py

```

Press q to quit.



\## Limits

\- Prototype only, not for real safety use

\- Points stop at the wrist, so fingertips can be missed

\- One camera can't judge depth



\## Next

\- Second camera angle

\- Draw the zone with the mouse

