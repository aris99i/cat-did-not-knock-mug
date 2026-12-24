# The Cat Clearly Did Not Knock Over That Mug

One square picture: a chubby orange tabby sits perfectly calm on the
kitchen counter, paws neat, eyes huge and innocent, looking up and away
as if it has never been near the scene. Beside it, a white coffee mug
lies freshly tipped on its side and dark coffee spreads across the
counter and drips off the edge.

The gag is meant to land at a glance: the calm cat, the fallen mug, the
spill, and a face that says the cat was nowhere near it.

## How it runs

`main.py` decodes the shipped picture (1024x1024, base64 in
`image_data.py`, JPEG under the 1 MiB gate) to `entry.png` in the output directory. No network, no randomness: every
run writes the identical bytes.

Built for the make.fun bounty "The Cat Clearly Did Not Knock Over That
Mug". The cat maintains its innocence.
