# Post ideas

Rough notes. Newest at the bottom.

## Your coding agent can do more than code

- Most people only use their agent for code. I use the same setup for a software
  product, 3D prints and writing posts.
- The trick isn't the prompt, it's the folder the agent works in.
- Five things to set up: purpose, operating rules, process, verification, learn.
- Link the video and the repo with the setup skill.

## Every check misses something

- Building the 3D-printing workspace: the slicer check said PASS while it was using
  the wrong printer's start code. It only checked that the slicer exited cleanly.
- A second agent reviewing the work caught it, not the check.
- Lesson: for every check, name one wrong result it would still pass.

## Don't start with skills

- Wrote my first print skill only after doing the same steps five times with the agent.
- Process goes in a doc first. A skill is the version the agent runs, and it points
  back to the doc.
- Skills written on day one describe a process you haven't done yet.
