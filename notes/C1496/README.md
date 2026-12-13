# Which seven neighbors belong together?

[Private visual guide (PDF)](visual_proof/sensors.pdf) · [Proof](proof.org) · [Certificate](certificate.org) · [Controls](opus.org) · [Build](#build)

Each trial activates twelve of 78 sensors in a hidden pattern. We know the possible patterns but someone has shuffled the wires. Each sensor has its own noise and can even reverse its response. Can we use the same readings to recover the wiring and calibrate all the sensors?

## Visual companion

On the cover of the [seven plates](visual_proof/sensors.pdf), one sensor has 21 partners with zero covariance. Seven of them are its neighbors in the hidden geometry. The clue comes from another 28 partners. Their covariance magnitudes coincide after calibration, even though they belong to two different relations. Repeated squaring modulo two and a support intersection separate the relations. Count ordinary two-step paths to find the seven neighbors.

The [private proof](proof.org) fixes the four families of activation sets from **q13-passant-code** and assumes independent channels conditional on the full activation set. All gains are nonzero. Pair tables identify the geometry up to its automorphism group, the four mixture weights and the channels up to a common sign choice with adjusted intercepts. One known gain sign suffices. So do joint third moments on distinct sensors. These are population statements. Plate 6 gives conservative sample bounds with a supplied gain floor. Plate 7 shows how the [separate certificate](certificate.org) can abstain without one.

In these plates “from the paper” refers to the private proof record and its supplement. The [blinded panel](opus.org) is a constructed test. No deployment or practical sample budget has been established.

[![Cover. A row of 77 partners has 21 zeros, 14 ones, 28 eights and 14 tens in corrected magnitude units.](visual_proof/pages/page-1.png)](visual_proof/sensors.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="#user-content-proof-plate-1"><img src="visual_proof/pages/page-2.png" width="110" alt="Go to proof plate 1"></a>
<a href="#user-content-proof-plate-2"><img src="visual_proof/pages/page-3.png" width="110" alt="Go to proof plate 2"></a>
<a href="#user-content-proof-plate-3"><img src="visual_proof/pages/page-4.png" width="110" alt="Go to proof plate 3"></a>
<a href="#user-content-proof-plate-4"><img src="visual_proof/pages/page-5.png" width="110" alt="Go to proof plate 4"></a>
<a href="#user-content-proof-plate-5"><img src="visual_proof/pages/page-6.png" width="110" alt="Go to proof plate 5"></a>
<a href="#user-content-proof-plate-6"><img src="visual_proof/pages/page-7.png" width="110" alt="Go to proof plate 6"></a>
<a href="#user-content-proof-plate-7"><img src="visual_proof/pages/page-8.png" width="110" alt="Go to proof plate 7"></a>
</p>

<details>
<summary><strong>Show or hide all 7 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Gain magnitudes one eighth, one quarter and one half turn the same true pair magnitude into three readings. Correcting both ends gives one half each time.](visual_proof/pages/page-2.png)](visual_proof/sensors.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Subtracting two edge sums controls a calibration difference. Gap cuts can leave two true relations in one band without splitting any relation.](visual_proof/pages/page-3.png)](visual_proof/sensors.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Successive binary matrix squares cycle three slots. Adding powers four and eight cancels a repeated component. Support intersection isolates relation nine.](visual_proof/pages/page-4.png)](visual_proof/sensors.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. In the integer square of relation nine only the seven incidence neighbors have zero common neighbors. Two other squares handle fused bands.](visual_proof/pages/page-5.png)](visual_proof/sensors.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. A sign tree admits two global orientations. The signed row sum recovers the same scale for both.](visual_proof/pages/page-6.png)](visual_proof/sensors.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Ordered distinct triples add to twice the sum of the centered cubes. The correct orientation gives the positive total 2376 over 169.](visual_proof/pages/page-7.png)](visual_proof/sensors.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Two zeros split under a small transfer. Overlapping intervals keep every true relation intact and can certify a degree-seven result.](visual_proof/pages/page-8.png)](visual_proof/sensors.pdf)

</details>

## Build

From notes/C1496 use `make -C visual_proof check` to compare the rebuilt PDF and eight PNGs with the checked-in files. Use `make -C visual_proof update` to regenerate both together. The pinned environment comes from papers/phasor-moments. This private draft has no public landing page.
