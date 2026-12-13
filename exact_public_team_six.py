"""H117 legacy / H122 corrected-prior public SIX contingent team plans.

On the fourth round, all six seats reconstruct the same publicly conditioned
physical-card world list, choose common private-pair -> card tables, and
coordinate-ascent their EXACT conditional team objective. Unlike the sampled
H74 planner, no Monte Carlo training or validation is needed when the world
list fits a PREAGREED computational cap. For larger public belief sets the
existing SIX protected shield is left entirely unchanged.

All hypothetical assignments are derived ONLY from public attributable
choices, known deterministic reference policy and physical deck. The actual
hidden opposing cards never enter a live decision.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb, factorial, prod
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from policy_conditioned_posterior import actual_shield


@lru_cache(maxsize=64)
def exact_public_team_plan_six(history, cap=2000, passes=2, order="forward", reference_id="old", weighting="legacy", starts="baseline", pair_polish=False, triple_polish=False):
    """Return (seat-specific public hypothetical-pair tables, mass, statistics).

    statistics=(number of rank worlds, reference winning weighted mass,
                optimized winning weighted mass, number of table flips).
    A zero mass means no plan was created (irreversible or over complexity cap).
    """
    history=tuple(history)
    if len(history)!=3 or cap not in (100, 2000, 10000) or passes not in (1,2,3):
        raise ValueError("six-player public third-round cut and fixed complexity")
    if order not in ("forward","reverse","best","even_odd","outside_in","best_four") or reference_id not in ("old","signal","h116","h172_learned","h172_far","h176_high_singleton","h181_thin20_spare","h183_rotating_certificate","h186_count_rotate_certificate","h205_passive_trained","h205_passive_highest","h208_favor_high","h208_favor_low","h210_parity_even_holder","h210_parity_odd_holder","h222_guard_obsolete","h222_guard_reroute","h230_mono_six","h230_two_six","h231_distance2","h231_distance3","h231_distance4","h247_one_shot","h248_elected_one_shot","h252_noisy_one","h265_rotate","h265_after_spender","h267_rotate_next","h268_least_exposed","h270_waiver","h270_force","h272_dual_certified","h276_shift_adjacent","h307_h295","h310_concentrated","h310_dispersed","h314_low","h314_high","h317_duplicate_cyclic","h317_low","h323_certificate","h323_mutex","h326_obsolete","h326_duplicate","h328_minimal","h331_phase","h340_public_card","h348_conserve","h348_promote2","h351_sparse2","h358_baseline_min4","h358_idle_min5","h358_idle_cycle5","h360_chain","h360_resource","h361_phase2","h361_phase23","h363_00","h363_01","h363_10","h363_11","h521_tri_heavy","h546_risk_safe","h629_single_low","h638_tiered_alternating","campaign_third_belief"):
        raise ValueError("preagreed ordering and opening only")
    if triple_polish and not pair_polish:
        raise ValueError("third-order polishing builds on H438 pair polishing")
    if weighting not in ("legacy", "initial"):
        raise ValueError("preagreed posterior weighting only")
    if starts not in ("baseline", "portfolio", "portfolio_parity"):
        raise ValueError("preagreed public plan starting codebooks only")
    if order in ("best","best_four"):
        # Preserve H196's forward-first tie convention exactly. Additional
        # candidate orders are PUBLIC deterministic hypothetical optimizers.
        choices=("forward","reverse") if order=="best" else (
            "forward","reverse","even_odd","outside_in")
        results=[exact_public_team_plan_six(
            history,cap,passes,direction,reference_id,weighting,starts,pair_polish,triple_polish)
                 for direction in choices]
        return max(results,key=lambda item:item[2][2])
    for _before,moves,_after in history:
        if len(moves)!=6 or tuple(p for p,_v in moves)!=tuple(range(6)):
            raise ValueError("requires simultaneous attributable one-card plays")
    target=history[-1][2]
    used=Counter(v for _before,moves,_after in history for _p,v in moves)
    remaining=tuple(3-used[v] for v in range(1,11))
    if min(remaining)<0 or sum(remaining)!=12:
        raise ValueError("invalid public deck conservation")
    if target>10 or any(remaining[v-1]==0 for v in range(target,11)):
        return ((),0,(0,0,0,0))
    pool=[v for v in range(1,11) for _ in range(remaining[v-1])]
    pairs=candidate_pairs(pool)
    if reference_id == "campaign_third_belief":
        # The third row is a publicly agreed, policy-conditioned team map.
        # Reconstruct its ACTUAL original 30-card action likelihood rather
        # than borrow H196\x27s incompatible H116-only posterior.
        from campaign_third_belief_six import CampaignThirdOpening
        reference=CampaignThirdOpening()
    elif reference_id == "h638_tiered_alternating":
        # H638: replay exact alternate-seat filler and 2 following rows under
        # original physical deal. H196/H314 posterior would be invalid here.
        from h638_tiered_alternating_six import H638Opening
        reference=H638Opening()
    elif reference_id == "h629_single_low":
        # H629 EXACT altered 3-row likelihood; never borrow H196/H314 posterior.
        from h629_one_nominee_low_six import H629Opening
        reference=H629Opening()
    elif reference_id == "signal":
        # H120's alternate opening changes the posterior likelihood;
        # never reuse the old H117 tables for a signaling history.
        from h120_signal_six import H120SignalOpening
        reference=H120SignalOpening()
    elif reference_id in ("h172_learned","h172_far"):
        # H172 must infer from the ALTERED, legally precommitted opening.
        from h172_selfconsistent_six import H172Reference
        reference=H172Reference(reference_id.split("_",1)[1])
    elif reference_id == "h176_high_singleton":
        from h176_selective_six import H176Opening
        reference=H176Opening()
    elif reference_id == "h181_thin20_spare":
        # H182: condition the public likelihood on the WHOLE predeclared
        # own-hand hash thinning rule, including counterfactual first moves.
        from h181_champion_anchored_thinning_standard import ChampionAnchoredThinning
        reference=ChampionAnchoredThinning(6,"thin20_spare")
    elif reference_id == "h183_rotating_certificate":
        # H184: infer under the full charter, its rotation and certificate.
        from h183_role_charter_standard import RoleCharter
        reference=RoleCharter(6,"rotating_certificate")
    elif reference_id == "h186_count_rotate_certificate":
        # H187 exact original-physical-deal posterior under complete new policy.
        from h186_count_certificate_standard import CountCertificateCharter
        reference=CountCertificateCharter(6,"count_rotate_certificate")
    elif reference_id in ("h205_passive_trained", "h205_passive_highest"):
        # H205: replay the ENTIRE changed opening before constructing the
        # original physical-deal posterior. Never borrow H196 tables here.
        from h203_passive_collateral_standard import H203PassiveCollateral, predeal_model
        if reference_id == "h205_passive_trained":
            reference = H203PassiveCollateral(6, predeal_model(6))
        else:
            from h204_public_order_standard import simple_model
            reference = H203PassiveCollateral(6, simple_model(6, "highest"))
    elif reference_id in ("h208_favor_high", "h208_favor_low"):
        # H208: the *fused* public claimant is a distinct predeclared
        # policy; do not borrow H205's different physical-deal likelihood.
        from h208_fused_collateral_six import opening as h208_opening
        reference = h208_opening(reference_id.replace("h208_", ""))
    elif reference_id in ("h210_parity_even_holder", "h210_parity_odd_holder"):
        # H210: replay all of H209's deliberate, own-hand parity signaling
        # when computing exact initial-deal compatible hypothetical worlds.
        from h209_active_parity_signal_standard import H209Signal
        reference=H209Signal(6,reference_id.replace("h210_parity_", ""))
    elif reference_id in ("h230_mono_six", "h230_two_six"):
        # H230: replay the ENTIRE H229 changed own-hand/public opening when
        # determining originally dealt physical-hand compatibility.
        # Never reuse H196's incorrect unaltered-opening posterior.
        from h229_private_monopoly_opening import H229Opening
        from standard_champions import pre_h126_six
        mode = ("monopoly_obsolete" if reference_id == "h230_mono_six"
                else "two_copy_obsolete")
        opening = H229Opening(6, mode)
        fourth = pre_h126_six()
        def reference(hand, target, history, seat, rng):
            if len(history) < 3:
                return opening(hand, target, history, seat, rng)
            return fourth(hand, target, history, seat, rng)
    elif reference_id in ("h231_distance2","h231_distance3","h231_distance4"):
        # H231: exactly reconstruct D-specific altered early choices under
        # the true initial physical deal, never recycling H196's prior.
        from h231_distance_guard_standard import H231Opening
        from standard_champions import pre_h126_six
        distance = int(reference_id[-1])
        opening = H231Opening(6, distance)
        fourth = pre_h126_six()
        def reference(hand, target, history, seat, rng):
            if len(history) < 3:
                return opening(hand,target,history,seat,rng)
            return fourth(hand,target,history,seat,rng)
    elif reference_id in ("h222_guard_obsolete", "h222_guard_reroute"):
        # H222: the original first three rounds are genuinely H219-guarded.
        # A changed opening REQUIRES a changed compatible physical-deal prior.
        # The fourth-round baseline uses the same H116 public action model
        # as the H196 posterior, avoiding circular H196 inference.
        from h219_last_copy_guard import LastCopyGuard
        from standard_champions import pre_h126_six
        mode = ("obsolete_only" if reference_id == "h222_guard_obsolete"
                else "resource_reroute")
        opening = LastCopyGuard(6, mode)
        fourth = pre_h126_six()
        def reference(hand, target, history, seat, rng):
            if len(history) < 3:
                return opening(hand, target, history, seat, rng)
            return fourth(hand, target, history, seat, rng)
    elif reference_id == "h247_one_shot":
        # H247: sender bit-or-erasure and third-round receiver reaction must
        # BOTH be replayed for EACH hypothetical initial physical hand.
        # In particular, unchanged actual rows do not make H196's old
        # posterior applicable: their counterfactual likelihood differs.
        from h247_coherent_early_signal_six import H247Opening
        from standard_champions import pre_h126_six
        changed = H247Opening()
        fourth = pre_h126_six()
        def reference(hand, target, history, seat, rng):
            if len(history) < 3:
                return changed(hand,target,history,seat,rng)
            return fourth(hand,target,history,seat,rng)
    elif reference_id == "h248_elected_one_shot":
        # H248: publicly elect sender from first-round attributable ranks,
        # then replay sender's bit/erasure and receiver's contingent response
        # for EVERY hypothetical initial physical hand.
        from h248_elected_sender_six import H248Opening
        from standard_champions import pre_h126_six
        changed = H248Opening()
        fourth = pre_h126_six()
        def reference(hand, target, history, seat, rng):
            if len(history) < 3:
                return changed(hand, target, history, seat, rng)
            return fourth(hand, target, history, seat, rng)
    elif reference_id == "h252_noisy_one":
        # H252: replay complete early resource-neutral noisy actions for EACH
        # hypothetical original initial deal. The old H196 likelihood cannot
        # be borrowed merely because the public counting targets agree.
        from h252_noisy_coherent_six import H252Opening
        from standard_champions import pre_h126_six
        changed = H252Opening()
        fourth = pre_h126_six()
        def reference(hand, target, history, seat, rng):
            if len(history) < 3:
                return changed(hand, target, history, seat, rng)
            return fourth(hand, target, history, seat, rng)
    elif reference_id in ("h265_rotate","h265_after_spender"):
        # H265: replay full altered third-last public rank mutex on every
        # hypothetical original physical hand, never H196 old likelihood.
        from h265_rank_mutex_standard import H265Opening
        from standard_champions import pre_h126_six
        changed=H265Opening(6,reference_id.replace("h265_",""))
        fourth=pre_h126_six()
        def reference(hand,target,history,seat,rng):
            if len(history)<3:
                return changed(hand,target,history,seat,rng)
            return fourth(hand,target,history,seat,rng)
    elif reference_id == "h267_rotate_next":
        # H267's full FIRST THREE rounds differ from H265 in the appointed
        # sole target claimant; reconstruct likelihood from the actual new
        # precommitted opening, never an H265 or H196 mismatched posterior.
        from h267_rotate_next_mutex import H267Opening
        from standard_champions import pre_h126_six
        changed=H267Opening(6,"rotate_next")
        fourth=pre_h126_six()
        def reference(hand,target,history,seat,rng):
            if len(history)<3:
                return changed(hand,target,history,seat,rng)
            return fourth(hand,target,history,seat,rng)
    elif reference_id == "h272_dual_certified":
        # H272 MUST replay changed two-seat opening for each hypothetical
        # ORIGINAL physical deal: do not borrow H267/H270 posterior support.
        from h272_two_seat_certified import H272Opening
        from standard_champions import pre_h126_six
        changed = H272Opening(6, "dual_certified")
        fourth = pre_h126_six()
        def reference(hand,target,history,seat,rng):
            if len(history)<3:
                return changed(hand,target,history,seat,rng)
            return fourth(hand,target,history,seat,rng)
    elif reference_id == "h276_shift_adjacent":
        # H276: changed third-round shifted-adjacent claimants require replay
        # of this EXACT publicly coordinated opening under every hypothetical
        # original 30-card deal, not H272 or H196's incompatible likelihood.
        from h276_shifted_six import H276Opening
        from standard_champions import pre_h126_six
        changed=H276Opening()
        fourth=pre_h126_six()
        def reference(hand,target,history,seat,rng):
            if len(history)<3:
                return changed(hand,target,history,seat,rng)
            return fourth(hand,target,history,seat,rng)
    elif reference_id == "h268_least_exposed":
        # H268: a public rank-custodian selected by LOWEST prior exposure to
        # ranks above target, with rank rotation only as a tie-breaker.
        # Replay this precise opening under each hypothetical ORIGINAL hand.
        from h268_least_exposed_six import H268Opening
        from standard_champions import pre_h126_six
        changed = H268Opening()
        fourth = pre_h126_six()
        def reference(hand,target,history,seat,rng):
            if len(history)<3:
                return changed(hand,target,history,seat,rng)
            return fourth(hand,target,history,seat,rng)
    elif reference_id in ("h270_waiver","h270_force"):
        # H270 must replay EACH changed opening when conditioning original deals.
        from h270_certified_mutex_six import H270Opening
        from standard_champions import pre_h126_six
        changed=H270Opening(reference_id.split("_",1)[1])
        fourth=pre_h126_six()
        def reference(hand,target,history,seat,rng):
            if len(history)<3:
                return changed(hand,target,history,seat,rng)
            return fourth(hand,target,history,seat,rng)
    elif reference_id == "h307_h295":
        # H307: replay H295's complete changed three-round public protocol
        # against EVERY hypothetical own hand. Never reuse H196's original
        # opening-conditioned posterior on an H295 source history.
        from h295_posterior_repair import H295PosteriorRepair
        reference = H295PosteriorRepair(6)
    elif reference_id in ("h310_concentrated", "h310_dispersed"):
        # H310: every hypothetical original initial hand must replay the
        # private-type FIRST-round H292/H196 mosaic and the public-stall
        # H186 monopoly-certificate branch of rounds TWO/THREE. Never use
        # H196's or H307's incompatible early-policy likelihood.
        from h310_public_mosaic_six import H310Opening
        reference = H310Opening(reference_id.replace("h310_", ""))
    elif reference_id in ("h314_low", "h314_high"):
        # H314 SIX's private singleton rank-one suppression is a new
        # opening policy. Original 30-card physically weighted worlds MUST
        # replay this exact predeal nomination and fallback in rounds 1-3.
        # Reusing H196/H310 hypothetical likelihood would leak inference.
        from h314_six_collision_firewall import H314Opening
        reference = H314Opening(reference_id.replace("h314_", ""))
    elif reference_id in ("h317_duplicate_cyclic", "h317_low"):
        # H317 correct original physical prior under FULL changed rank charter.
        from h317_six_rank_firewall import H317Opening
        reference=H317Opening(reference_id.replace("h317_", ""))
    elif reference_id in ("h323_certificate", "h323_mutex"):
        # H323 replay full altered first THREE rounds for each hypothetical
        # ORIGINAL physical deal, not H196 or H317's old likelihood.
        from h323_middle_round_codesign import H323Opening
        reference=H323Opening(reference_id.replace("h323_", ""))
    elif reference_id in ("h326_obsolete", "h326_duplicate"):
        # H326: reconstruct EACH hypothetical original 30-card deal under
        # the exact private pair certificate, public nomination and fallback.
        # H196/H317/H323 early-action likelihoods differ and are NOT reusable.
        from h326_middle_round_pair_cert import H326Opening
        reference = H326Opening(reference_id.replace("h326_", ""))
    elif reference_id == "h328_minimal":
        # H328 changed first three rounds: reconstruct true original deck prior.
        from h328_minimal_mutation_six import H328Opening
        reference = H328Opening()
    elif reference_id == "h331_phase":
        # H331's reachable second-round phase charter changes its likelihood.
        # Hypothetical private worlds replay THIS complete three-round policy.
        from h331_second_round_phase_six import H331Opening
        reference = H331Opening()
    elif reference_id == "h340_public_card":
        # H340's elected second-round seat depends on the entire PUBLIC
        # attributable first card. Replay the changed rule for EVERY possible
        # original hidden hand, not the H331 or H196 belief distribution.
        from h340_learned_public_nominee_six import H340Opening
        reference = H340Opening()
    elif reference_id in ("h348_conserve","h348_promote2"):
        # H348 changes FIRST-round singleton rank1 nomination and safe rank2..5
        # filler policy. Reconstruct EVERY original 30-card hypothetical hand
        # using exactly this new policy, not H317/H196's incompatible prior.
        from h348_single_nominee_safe_chart_six import H348Opening
        reference=H348Opening(reference_id.replace("h348_",""))
    elif reference_id == "h351_sparse2":
        # H351 changes one rank-2 public singleton nominee and associated
        # filler choices. Reconstruct every original 30-card hypothetical
        # hand against the exact NEW three-round policy, not H348/H196.
        from h351_sparse_rank_two_six import H351Opening
        reference=H351Opening()
    elif reference_id in ("h358_baseline_min4","h358_idle_min5",
                          "h358_idle_cycle5"):
        # H358 changes FIRST-round ranks1..4 nomination, hand-only private
        # certificate, and high-card fallback. Recondition all original
        # physical private histories on the EXACT affected reference policy.
        # Never recycle H196/H351/H348 original-deck posterior tables.
        from h358_real_six_rank_four import H358Opening
        reference=H358Opening(reference_id.replace("h358_",""))
    elif reference_id in ("h360_chain","h360_resource"):
        # Every counterfactual original private five-card hand must replay
        # the correct NEW rank1..5 full-cover chart and resource rule.
        # No H196, H348, or H358 historical posterior can be substituted.
        from h360_five_rank_full_cover_six import H360Opening
        reference=H360Opening(reference_id.replace("h360_",""))
    elif reference_id in ("h361_phase2", "h361_phase23"):
        # H361 modifies SECOND and optionally THIRD round after H360's changed
        # full-cover first move. Every hypothetical ORIGINAL initial private
        # hand must replay BOTH modified public decisions to condition belief.
        # Borrowing H360/H331/H196 prior would be a wrong likelihood.
        from h361_phase_rescue_full_cover_six import H361Opening
        reference=H361Opening(reference_id.replace("h361_", ""))
    elif reference_id in ("h363_00", "h363_01", "h363_10", "h363_11"):
        # H363: FOUR legally playable SIX first-round factorial policies,
        # followed by frozen original second/third actions. Every private
        # hypothetical initial hand MUST replay this exact changed policy.
        # Never substitute any H358/H360 posterior for the 01/10 bridges.
        from h363_factorial_rank_five_six import H363Opening
        reference = H363Opening(reference_id.replace("h363_", ""))
    elif reference_id == "h521_tri_heavy":
        # H521 has a DIFFERENT rank1/rank2/rank3 public claimant
        # and private duplicate-heavy rank4..10 filler first row.
        # Recondition EVERY hypothetical original private five-card hand
        # on the actual H521 first-three-row policy, never H196's history.
        from h521_tri_heavy_coherent_six import H521Opening
        reference = H521Opening()
    elif reference_id == "h546_risk_safe":
        # H546 changed first-row charter requires a DIFFERENT original-deal
        # posterior. Replay every hypothetical private original five-card
        # deal under the exact H546 three-row public policy.
        from h546_rank_safe_coherent_six import H546Opening
        reference = H546Opening()
    elif reference_id == "h116":
        # H116 has the same first three rounds as the old shield, but
        # a different fourth-round prescription in certified-zero states.
        from standard_champions import pre_h126_six
        reference=pre_h126_six()
    else:
        reference=actual_shield(6)
    options=[]
    for seat in range(6):
        available=[]
        for pair in pairs:
            if not prior_play_compatible(reference,pair,history,seat):
                continue
            try:
                old=reference(pair,target,history,seat,Random(0))
            except AssertionError as exc:
                if "actual policy makes observed transcript impossible" in str(exc):
                    continue
                raise
            if old not in pair:
                raise AssertionError(("not a legal hypothetical action",seat,pair,old))
            available.append((pair,pair.index(old)))
        if not available:
            raise AssertionError(("no locally compatible six-seat pairs",seat))
        options.append(tuple(available))

    @lru_cache(maxsize=None)
    def count_worlds(seat,left):
        if seat==6:return int(not any(left))
        total=0
        for pair,_ in options[seat]:
            x,y=pair[0]-1,pair[1]-1
            if left[x]<(2 if x==y else 1) or left[y]<1:
                continue
            nxt=list(left);nxt[x]-=1;nxt[y]-=1
            total+=count_worlds(seat+1,tuple(nxt))
        return total
    nworld=count_worlds(0,remaining)
    if nworld==0:
        raise AssertionError("no globally consistent physical opening")
    if nworld>cap:
        return ((),0,(nworld,0,0,0))

    # H122: old experiments weight just the twelve residual rank copies.
    # That is NOT the physical likelihood conditional on rank-dependent
    # public plays. Correct likelihood counts all 30 ORIGINAL labeled-card
    # assignments to initial five-card hands. Preserve legacy outputs
    # unchanged for historical frozen experiment reproducibility.
    initial_denominators = None
    if weighting == "initial":
        shown_by_seat = [Counter(v for _before, moves, _after in history
                                for p, v in moves if p == seat)
                         for seat in range(6)]
        initial_denominators = tuple(
            tuple(prod(factorial(shown_by_seat[seat][v] + pair.count(v))
                       for v in range(1, 11))
                  for pair, _baseline in seat_options)
            for seat, seat_options in enumerate(options))
    world_indices=[]
    chosen=[0]*6
    def visit(seat,left,weight,denominator=1):
        if seat==6:
            if any(left):raise AssertionError("world left physical cards unused")
            if weighting == "legacy":
                actual_weight = weight
            else:
                # For each rank v the ORIGINAL three labeled copies are
                # allocated across six initial hands in
                # 3! / product_seat factorial(played_sv + held_sv) ways.
                # The numerator 6**10 is constant for the entire deck.
                numerator = 6**10
                if numerator % denominator:
                    raise AssertionError("noninteger initial-deal multiplicity")
                actual_weight = numerator // denominator
            world_indices.append((tuple(chosen),actual_weight))
            return
        for idx,(pair,_baseline) in enumerate(options[seat]):
            x,y=pair[0]-1,pair[1]-1
            if left[x]<(2 if x==y else 1) or left[y]<1:continue
            ways=comb(left[x],2) if x==y else left[x]*left[y]
            nxt=list(left);nxt[x]-=1;nxt[y]-=1
            chosen[seat]=idx
            visit(seat+1,tuple(nxt),
                  weight*ways if weighting == "legacy" else weight,
                  denominator*initial_denominators[seat][idx]
                  if weighting == "initial" else denominator)
    visit(0,remaining,1)
    if len(world_indices)!=nworld:
        raise AssertionError(("inconsistent rank-world counts",len(world_indices),nworld))
    mass=sum(weight for _indices,weight in world_indices)
    bound = (7484400 if weighting == "legacy"
             else factorial(30)//factorial(5)**6)
    if not 0 < mass <= bound:
        raise AssertionError(("bad physical world mass",weighting,mass))

    # H133: preserve the original optimizer as the first portfolio member.
    # Each additional seed is a public deterministic codebook over hypothetical
    # PRIVATE pairs. Actual other players' unplayed cards are never consulted.
    def seed_tables(kind):
        result = []
        for seat, seat_options in enumerate(options):
            choices = []
            for pair, baseline in seat_options:
                if pair[0] == pair[1]:
                    selection = 0
                elif kind == "baseline":
                    selection = baseline
                elif kind == "min":
                    selection = 0
                elif kind == "max":
                    selection = 1
                elif kind == "complement":
                    selection = 1 - baseline
                elif kind == "cyclic":
                    selection = (seat + pair[0] + pair[1] + target) % 2
                elif kind == "even_high":
                    selection = int(seat % 2 == 0)
                elif kind == "odd_high":
                    selection = int(seat % 2 == 1)
                elif kind == "near_target":
                    selection = int(abs(pair[1]-target) < abs(pair[0]-target))
                elif kind == "far_target":
                    selection = int(abs(pair[1]-target) > abs(pair[0]-target))
                else:
                    raise ValueError("unsupported public initialization")
                choices.append(selection)
            result.append(choices)
        return result

    @lru_cache(maxsize=100000)
    def win(actions):
        counts=[0]*10
        for value in actions:counts[value-1]+=1
        return int(win_from_fourth(target,tuple(counts),remaining))
    def action_tuple(indices, tables):
        return tuple(options[seat][indices[seat]][0][tables[seat][indices[seat]]]
                     for seat in range(6))
    def expected(tables):
        return sum(weight*win(action_tuple(indices,tables))
                   for indices,weight in world_indices)

    original=expected(seed_tables("baseline"))
    best_score=-1
    best_tables=None
    best_flips=0
    seats={
        "forward":(0,1,2,3,4,5),
        "reverse":(5,4,3,2,1,0),
        "even_odd":(0,2,4,1,3,5),
        "outside_in":(0,5,1,4,2,3),
    }[order]
    # Deterministic ordering and strict objective comparisons make ties
    # prefer the historical champion, which is always candidate number one.
    kinds=("baseline",) if starts=="baseline" else (
        ("baseline","min","max","complement","cyclic")
        if starts=="portfolio" else
        ("baseline","min","max","complement","cyclic",
         "even_high","odd_high","near_target","far_target"))
    for kind in kinds:
        tables=seed_tables(kind)
        flips=0
        for _pass in range(passes):
            changed=0
            for seat in seats:
                gains=[0]*len(options[seat])
                for indices,weight in world_indices:
                    idx=indices[seat]
                    pair,_old=options[seat][idx]
                    if pair[0]==pair[1]:
                        continue
                    actions=list(action_tuple(indices,tables))
                    baseline_score=win(tuple(actions))
                    actions[seat]=pair[1-tables[seat][idx]]
                    gains[idx]+=weight*(win(tuple(actions))-baseline_score)
                for idx,gain in enumerate(gains):
                    if gain>0:
                        tables[seat][idx]=1-tables[seat][idx]
                        changed+=1
            flips+=changed
            if not changed:break
        improved=expected(tables)
        if improved>best_score:
            best_score=improved
            best_tables=tables
            best_flips=flips
    if best_score<original:
        raise AssertionError(("public portfolio worse than champion",
                              original,best_score))
    if pair_polish:
        # Frozen H438: a genuine paired-PRIVATE-TYPE escape from single-type
        # coordinate stationarity, on EXACT originally weighted hypothetical
        # worlds, never the true opponents' unplayed private hands.
        from h438_pair_synergy_six import pair_polish_exact
        improved, polished_score, pair_moves = pair_polish_exact(
            options, world_indices, win, best_tables, max_swaps=2)
        if polished_score < best_score:
            raise AssertionError("H438 expected-score regression")
        best_tables, best_score = improved, polished_score
        best_flips += 2*pair_moves
    if triple_polish:
        # H599 original-physical posterior: ONLY simultaneous flips of
        # THREE cooccurring *hypothetical private types*. Never actual
        # opponent hands; opening, likelihood and old defaults unchanged.
        from h599_triple_synergy_six import triple_polish_exact
        improved, polished_score, triple_moves = triple_polish_exact(
            options, world_indices, win, best_tables, max_swaps=2)
        if polished_score < best_score:
            raise AssertionError("H599 exact expected-score regression")
        best_tables, best_score = improved, polished_score
        best_flips += 3*triple_moves
    result=tuple({pair:pair[best_tables[seat][idx]]
                  for idx,(pair,_default) in enumerate(opts)}
                 for seat,opts in enumerate(options))
    return result,mass,(nworld,original,best_score,best_flips)

@dataclass(frozen=True)
class ExactPublicTeamSix:
    cap:int=2000
    passes:int=2
    order:str="forward"

    def __post_init__(self):
        if self.cap not in (100,2000,10000) or self.passes not in (1,2,3) or self.order not in ("forward","reverse","best"):
            raise ValueError("invalid public SIX planning convention")

    def __call__(self,hand,target,history,player,rng):
        base=actual_shield(6)(hand,target,history,player,rng)
        if len(history)!=3 or len(hand)!=2:
            return base
        tables,_mass,_stats=exact_public_team_plan_six(
            tuple(history),self.cap,self.passes,self.order)
        if not tables:return base
        pair=tuple(sorted(hand))
        if pair not in tables[player]:
            raise AssertionError(("true SIX pair missing from exact public support",
                                  player,pair))
        move=tables[player][pair]
        if move not in hand:raise AssertionError("exact public plan chose absent card")
        return move


def cohort(start,count,audit=8):
    from game import deal,play
    from final_round_reservation import independent_replay
    from last_copy_shield_standard import paired
    base=actual_shield(6)
    arms={"champion":base,"exact_2000":ExactPublicTeamSix(2000,2),
          "exact_10000":ExactPublicTeamSix(10000,2)}
    out={name:bytearray(count) for name in arms}
    witnesses={}
    coverage=Counter()
    for i in range(count):
        seed=start+i
        physical=deal(6,Random(seed))
        histories={}
        for name,policy in arms.items():
            won,history=play(physical,policy,Random(seed+10_000_000),
                             cards_per_turn=1,trace=True)
            out[name][i]=won;histories[name]=history
            if i<audit:
                assert (independent_replay(physical,history)>10)==won
                assert all(tuple(p for p,_v in moves)==tuple(range(6))
                           for _before,moves,_after in history)
        for name in ("exact_2000","exact_10000"):
            assert histories[name][:3]==histories["champion"][:3],seed
            if out[name][i] and not out["champion"][i]:
                witnesses.setdefault((name,"rescue"),seed)
            if out["champion"][i] and not out[name][i]:
                witnesses.setdefault((name,"regression"),seed)
        if len(histories["champion"])<=3:continue
        prefix=tuple(histories["champion"][:3])
        for cap in (2000,10000):
            tables,mass,stats=exact_public_team_plan_six(prefix,cap,2)
            if not tables:
                coverage[(cap,"skipped")]+=1
                continue
            coverage[(cap,"planned")]+=1
            coverage[(cap,"rank_worlds")]+=stats[0]
            coverage[(cap,"flips")]+=stats[3]
            assert stats[2]>=stats[1]
            if i<audit:
                remaining=[list(h) for h in physical]
                for _before,moves,_after in prefix:
                    for p,v in moves:remaining[p].remove(v)
                for p,hand in enumerate(remaining):
                    pair=tuple(sorted(hand))
                    assert pair in tables[p] and tables[p][pair] in pair
    print("H117_EXACT_SIX",start,count,"wins",
          {name:sum(results) for name,results in out.items()},
          "coverage",dict(coverage),
          "witnesses",{str(k):v for k,v in witnesses.items()},flush=True)
    for name in ("exact_2000","exact_10000"):
        r,l,d,h=paired(out[name],out["champion"])
        print("H117_PAIRED",start,count,name,"rescues",r,
              "regressions",l,"delta_pp",round(d,6),
              "half95_pp",round(h,6),flush=True)
    return out

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=8)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
