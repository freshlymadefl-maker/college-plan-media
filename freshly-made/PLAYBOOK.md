
## Keep words off the edges (Lauren, Dec 30 2026)
- She loved the grid but some words got clipped on the profile. The profile grid trims about 34 px off each side of a 4:5 post and the top and bottom 240 px of a Reel.
- Photo covers: words, boxes and the handle stay between x 90 and x 990. `kit/safe.py` does this by itself in render.py, face.py and play.py. Doodles and photos can still run off the edge.
- Reel titles start at y 270 or lower. Look at every new cover at the grid crop before scheduling.
