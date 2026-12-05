; Positive-weight interior test for the published WW box (31,26),
; action (42013,28), support 7, identity deck. Each variable is
; 96 times its physical coordinate. The admitted model is interior; the adverse shift is infeasible even in the closed box.
(set-logic QF_LIA)
(declare-const a Int)
(declare-const b Int)
(declare-const c Int)
(declare-const d Int)
(declare-const t Int)
(assert (and (<= 0 a) (<= a 96) (<= 0 b) (<= b 96)
             (<= 0 c) (<= c 96) (<= 0 d) (<= d 96)
             (< (- 192) t) (< t 192)))
(assert (= (+ (* (- 2) b) (* 2 c) (* (- 2) d) (- t)) 0))
(assert (= (+ (* (- 2) a) (- t)) 0))
(assert (= (+ (* (- 2) b) (* (- 2) c) (* 2 d) (- t)) (- 192)))
(assert (= (+ (* (- 2) a) (* (- 2) b) (* 2 d)) (- 192)))
(push 1)
(assert (= (+ (* (- 2) a) (* (- 2) c)) (- 192)))
(check-sat)
(pop 1)
; Raising the fifth period shift by one changes this RHS by 6*96.
(assert (= (+ (* (- 2) a) (* (- 2) c)) 384))
(check-sat)
