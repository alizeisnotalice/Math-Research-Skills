# Auxiliary quadratic-discriminant local conditions

Scoped reference. *The Selmer converse for elliptic curves at every prime*
(OpenAI, 7 Oct 2026), SHA-256
`bdb2f21b345a4f0fc9943a4e39bee27fedae5cf1e6842c40b3a77bd528ddea01`,
physical pp. 7--8, Lemma 2.3 and its proof. [Pinned PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/main.pdf).

For a fixed conductor \(N\), prime \(p\), and supplied negative odd
fundamental discriminants \(D,D'\), the finite arithmetic interface checks
that every prime dividing \(2Np\) has Kronecker symbol one for each
discriminant, that the discriminants are coprime, and that
\((D/|D'|)=1\).  It additionally reports the particular CRT sufficient
pattern used in the proof: \(D'\equiv-1\pmod{|D|}\) and
\(D'\equiv1\) modulo \(8\operatorname{rad}(Np)\).

Run `scripts/audit_auxiliary_quadratic_discriminants.py N p D D_prime`.
The output is an exact audit of the supplied integers.  It does not prove the
positive-density selection, minimal analytic rank, any Selmer assertion,
unramifiedness after omitted exclusions, or the source's global converse.
