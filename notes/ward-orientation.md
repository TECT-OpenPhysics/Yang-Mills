# A one-link test of transport orientation

**Question.** When a spatial base link moves, two different experiments can be described informally as “the response.” The first pushes the Wilson probability forward by the link flow and then conditions on the original base. The second keeps the Wilson probability fixed and conditions on the forward-displaced base. This note gives a configuration where the two conditional histories can be distinguished before any averaging. It does not decide whether a particular plaquette has the same expectation in both experiments.

### Setting

Take pure SU(2) with the fundamental Wilson action on an untwisted periodic lattice of spatial size 16 and temporal period 16. Both lattice spacings are one, the link measure is normalized Haar, and the coupling satisfies $1 \le \beta \le 2$. Write $s(P)=\operatorname{ReTr}(P)/2$. The mark changes only the positive axis-2 link at spatial point $x=(1,1,1)$ on slice 0. It uses the difference of the two oriented (1,2) plaquette sines: see [Kirk, v4](https://zenodo.org/records/21765806), printed pp. 82–83, equations (123)–(135). We use the preprint for its finite-cutoff definitions, not as an accepted solution of the Clay problem. The choice of flow time $\tau=\log 2$ is ours.

### Calculation

Let $H=\mathrm{diag}(i,-i)$. Start the marked link at the identity. Set the two parallel links at $x+\hat1$ and $x-\hat1$ to $H$ and $-H$. Copy the same pattern to time slice 1; all other links, including the temporal ones, are identity. There are no boundary coincidences.

On the marked link the clover flow is

$$
z(t)=\operatorname{sech}(t)I+\tanh(t)H.
$$

Indeed, writing $z=cI+dH$ gives $c'=-dc$, $d'=c^2$ and $c^2+d^2=1$. Thus $z(\pm\tau)=(4I\pm3H)/5$. The flow time is not the physical time separation between the slices.

For any positive microscopic density $r$ and link vector field $Y$, use the Haar integration-by-parts score $S_Y(r)=-\mathrm{div}_{H}Y-Y\log r$. In its difference from the Wilson score the divergence cancels. At time slice 1 let $w=I$ be the copy of the marked link and use its clover direction $Yw=H$. The future temporal plaquette has trace $s(zw^{-1})$; hence $Y w^{-1}=-H$ here.

If $F_t$ moves only the marked base link and $P$ is the Wilson law, conditioning $(F_t)_*P$ on base $u$ selects the old base $F_{-t}u$. To represent conditioning the original Wilson law on the **forward** base one therefore needs the **inverse** push. The change-of-variables Jacobian depends only on the base, so its terminal derivative is zero. At the chosen history the two relative terminal scores are:

| Law | Relative score at the chosen history |
| --- | ---: |
| Inverse push: condition the original law at the forward base | $-3\beta/5$ |
| Forward push: move the law, then hold the base fixed | $+3\beta/5$ |

In particular the entire conditional histories cannot coincide here: a normalizing factor that depends only on the base disappears under the terminal derivative. Along the two flows the reference values are $-\beta\tanh t$ and $+\beta\tanh t$. Reversing the written orientation of the loop leaves its real trace unchanged, a useful independent sign check.

### What remains unresolved

The target observation is a **normalized expectation** on the adjacent slice, of a plaquette with its vacuum coarse-conditional mean subtracted. It is not the above score evaluated at one history. The source-specific finite-time expectation is unknown; neither sign in the table is its value. No lattice spacing, spatial volume, or temporal-period limit is taken here. There is no claim about a reconstructed physical Hamiltonian or its spectrum.

[Run the exact arithmetic check](../checks/ward_orientation.py) or [inspect the limited Lean lemmas](../checks/KirkOffBaseWard.lean).
