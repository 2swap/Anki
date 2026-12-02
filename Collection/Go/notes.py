"""The Go deck's notes, transcribed from Sensei's Library diagrams.

to_move: who moves first in the position. player: the side the person plays on
the "play out" card (always the side whose result the lines show correctly).
Lines only contain moves that the source endorses for `player`; the other side's
moves may include the mistakes the source discusses.
"""
from sensei import *

S = seq
X, O = 'X', 'O'


def mv(c, s):
    return [('X' if c == 'B' else 'O', pt(s))]


# ============================ L group ============================
LG = 'L-group'
note(title='L group', base=(LG, 1), to_move=X, player=O,
     status='Dead, even if Black plays first.',
     prompt='Black tries to live. Kill as White.',
     notes='"The L group is dead." Every black attempt fails: White answers each 1-2 point or descent with the vital point or a hane, '
           'leaving Black a bulky five or a single eye.',
     lines=[Line(S(LG, 4), end='Dead.'), Line(S(LG, 5), end='Dead.')])
for _k, _w, _n in ((2, 'the 1-3 point on the left', 'The inside attachment at the 2-2 point leaves a bulky five minus a stone.'),
                   (3, 'the 1-2 point on top', 'White takes the vital point of the bulky five.'),
                   (6, 'the 2-2 point', 'The vital point, then the hane, kills again.'),
                   (7, 'the descent on top', 'The hane reduces the eyespace to a bulky five.'),
                   (8, 'the descent on the left', 'The hane turns it into a bulky five at best, then White takes the vital point.')):
    note(title=f'L group: Black plays {_w}', base=(LG, 1), pre=S(LG, _k, upto=1), to_move=O, player=O,
         status='Dead.', prompt=f'Black played {_w}. Kill as White.', notes=_n,
         lines=[Line(S(LG, _k, first=2), end='Dead.')])
note(title='L group: Black plays the 2-2 point after the hane', base=(LG, 1), pre=S(LG, 4, at={5: 'W6'}, upto=5), to_move=O, player=O,
     status='Dead: one eye.', prompt='Black played the 2-2 point instead of the 1-3 point. Kill as White.',
     notes='White plays the 1-3 point, and Black again has only one eye.',
     lines=[Line(list(S(LG, 4, at={6: 'B5'}, first=6)), end='Dead.')])  # list: `at` moves before `first` defeat the diagram check

# ============================ L+1 groups ============================
L1 = 'L+1 group'
note(title='L+1 group (leg on the short side), Black to play', base=(L1, 1), to_move=X, player=X,
     status='Unsettled: Black to play lives.',
     prompt='Black to play and live.',
     notes='The 1-2 point lives. Other defences can end in ko or seki.',
     lines=[Line(S(L1, 2), end='Alive.')])
note(title='L+1 group (leg on the short side), White to play', base=(L1, 1), to_move=O, player=O,
     status='Unsettled: White to play kills.',
     prompt='White to play and kill.',
     notes='The hane reduces Black to the L group, which is dead. The 2-2 attachment also kills (after it, '
           'the two eye-stealing points are miai), but attacking from the outside first is usually better.',
     lines=[Line(S(L1, 6), end='Dead: an L group.'), Line(S(L1, 7), end='Dead: the two remaining points are miai.')])
note(title='L+1 group (short-side leg) with a hane on top', base=(L1, 9), to_move=O, player=O,
     status='Dead if White plays first: hane, then the 2-2 placement.',
     prompt='White to play and kill.',
     notes='The throw-in that kills the plain L+1 group fails here: Black jumps to the 2-1 point and lives. '
           'Instead White hanes on the left, places at 2-2, and finishes with a throw-in. '
           'The White stone at the 2-7 point matters.',
     lines=[Line(S(L1, 11), end='Dead.')])
note(title='L+1 group (leg on the long side), Black to play', base=(L1, 19), to_move=X, player=X,
     status='Unsettled: Black to play lives.',
     prompt='Black to play and live.',
     notes='The 2-2 point is the vital point. The 1-2 point also lives but gives up endgame value, '
           'and the 1-3 point lives smaller still (4 points instead of 6).',
     lines=[Line(S(L1, 20), end='Alive.'),
            Line(mv('B', 'ab'), end='Alive, but White may later threaten it.'),
            Line(S(L1, 22), end='Alive, but White\'s hane on top is sente.')])
note(title='L+1 group (leg on the long side), White to play', base=(L1, 19), to_move=O, player=O,
     status='Unsettled: White to play kills.',
     prompt='White to play and kill.',
     notes='The hane on the left side kills by reducing Black to an L group, which is dead.',
     lines=[Line(S(L1, 23), end='Dead: Black is reduced to an L group.')])
note(title='L+1 group (long-side leg) with a hane on the left', base=(L1, 24), to_move=O, player=O,
     status='Dead if White plays first: the 2-2 placement.',
     prompt='White to play and kill.',
     notes='The throw-in from the side no longer works, because Black captures three stones for an eye. '
           'White goes straight to the 2-2 point instead.',
     lines=[Line(S(L1, 26), end='Dead.')])
note(title='L+1 group (long-side leg) with hanes on both sides', base=(L1, 27), to_move=O, player=O,
     status='Ko if White plays first.',
     prompt='White to play: get a ko.',
     notes='With both hane stones, the best White can do is the 2-2 attachment, which leads to a ko.',
     lines=[Line(S(L1, 28), end='Ko.')])
note(title="L+1 group with hanes on both sides: Black's best resistance", base=(L1, 27), pre=S(L1, 28, upto=1), to_move=X, player=X,
     status='Ko: the best Black can do.', prompt='White attached at the 2-2 point. Black to play: get a ko.',
     notes="The attachment leads to ko; this is Black's best answer.",
     lines=[Line(S(L1, 28, first=2), end='Ko.')])
note(title='L+1 group with a weak leg, Black to play', base=(L1, 29), to_move=X, player=X,
     status='Unsettled: Black lives at the 2-2 point.',
     prompt='Black to play and live.',
     notes='The same point is vital for both sides: White kills there, Black lives there.',
     lines=[Line(mv('B', 'bb'), end='Alive.')])
note(title='L+1 group with a weak leg, White to play', base=(L1, 29), to_move=O, player=O,
     status='Unsettled: White kills at the 2-2 point.',
     prompt='White to play and kill.',
     notes='The same point is vital for both sides: White kills there, Black lives there.',
     lines=[Line(mv('W', 'bb'), end='Dead.')])

# ============================ J groups ============================
JG = 'J group'
note(title='J group, White to play', base=(JG, 1), to_move=O, player=O,
     status='Unsettled: White to play kills.',
     prompt='White to play and kill.',
     notes='Hane, placement on the vital point, descent, throw-in: a complete display of the killing techniques. '
           'The hane and placement can be played in either order. Known in China as the big pig\'s snout. '
           'Without the White stone below on the left edge, Black could escape and get a ko.',
     lines=[Line(S(JG, 2), end='Dead.')])
note(title='J group: Black tries to escape along the edge', base=(JG, 1), pre=S(JG, 5, upto=4), to_move=O, player=O,
     status='Dead.', prompt='After the hane and the placement, Black tried to escape down the left edge. White to play and kill.',
     notes='With the White stone below on the left edge, the escape fails: White finishes the group off.',
     lines=[Line(S(JG, 5, first=5), end='Dead.')])
note(title='J group, Black to play', base=(JG, 1), to_move=X, player=X,
     status='Unsettled: Black to play lives.',
     prompt='Black to play and live.',
     notes='Black lives best on the 1-2 point (the point White would use for the placement), with six points.',
     lines=[Line(mv('B', 'ab'), end='Alive with six points.')])
note(title='J group with a push', base=(JG, 6), to_move=O, player=O,
     status='Dead if White plays first. No ko.',
     prompt='White to play and kill.',
     notes='Descent, hane, then the placement: Black has no chance for a ko. (Gokyo Shumyo, section 2, problem 9.)',
     lines=[Line(S(JG, 6), end='Dead.')])
note(title='J group with an extra hane', base=(JG, 7), to_move=O, player=X,
     status='Alive, even if White plays first. No ko.',
     prompt='White attacks. Black to live.',
     notes='Against White\'s hane on top and descent on the left, Black lives. Black must not answer on the corner side '
           'of the hane, or Black dies as the J group without the hane does.',
     lines=[Line(S(JG, 8), end='Alive.')])
note(title='Straight J group', base=(JG, 11), to_move=O, player=O,
     status='Ko if White plays first (White captures first).',
     prompt='White to play: get the best result.',
     notes='Descending to the edge instead of the hanging connection improves Black\'s corner: White\'s best is a ko. '
           'The 2-1 hane then the 1-2 placement is the representative way; the 2-2 point first is a mistake, '
           'and Black lives with two eyes.',
     lines=[Line(S(JG, 11), end='Ko, White makes the first capture.')])
note(title="Straight J group: Black's best resistance", base=(JG, 11), pre=S(JG, 11, upto=1), to_move=X, player=X,
     status='Ko: the best Black can do.', prompt='White played the 1-3 point on top. Black to play: get a ko.',
     notes='The best White can do is ko, with White making the first capture. Black resists to reach it.',
     lines=[Line(S(JG, 11, first=2), end='Ko, White makes the first capture.')])
note(title='Straight J group with an outside liberty', base=(JG, 16), to_move=O, player=O,
     status='Still ko if White plays first.',
     prompt='White to play: get the best result.',
     notes='The second ko method (starting at the 1-3 point) fails with an outside liberty: Black sacrifices two stones and lives. '
           'The good method, hane then placement, still makes a ko.',
     lines=[Line(S(JG, 16), end='Ko.')])
note(title="Straight J group with an outside liberty: Black's best resistance", base=(JG, 16), pre=S(JG, 16, upto=1), to_move=X, player=X,
     status='Ko: the best Black can do.', prompt='White played the 1-3 point on top. Black to play: get a ko.',
     notes='The good ways to make the first ko still work with an outside liberty. Black resists to reach it.',
     lines=[Line(S(JG, 16, first=2), end='Ko.')])
note(title='Straight J group with an extra hane', base=(JG, 19), to_move=O, player=O,
     status='Ko if White plays first and Black has no outside liberties.',
     prompt='White to play: get the best result.',
     notes='The hane at the 3-1 point is wrong: Black\'s 1-3 point is a tesuji for life. With no outside liberties, '
           'the 1-3 point leads to a ko. With an outside liberty, Black is unconditionally alive.',
     lines=[Line(S(JG, 19), end='Ko.')])
note(title="Straight J group with an extra hane: Black's best resistance", base=(JG, 19), pre=S(JG, 19, upto=1), to_move=X, player=X,
     status='Ko: the best Black can do.', prompt='White played the 1-3 point on the left. Black to play: get a ko.',
     notes='With no outside liberties, White gets a ko; Black resists to reach it.',
     lines=[Line(S(JG, 19, first=2), end='Ko.')])
note(title='Straight J group with an extra hane and an outside liberty', base=(JG, 20), to_move=O, player=X,
     status='Alive, even if White plays first.',
     prompt='White attacks. Black to live.',
     notes='With an outside liberty this shape is unconditionally alive. White can still capture two stones, '
           'then Black takes back at the 1-2 point.',
     lines=[Line(S(JG, 20), end='Alive (Black recaptures at the 1-2 point).')])

# ============================ Short J groups ============================
SJ = 'Short J Group'
note(title='Short J group', base=(SJ, 2), to_move=O, player=X,
     status='Alive, even if White plays first.',
     prompt='White attacks. Black to live.',
     notes='Black needs the right answer to each attack. The hane then descent on the left is White\'s strongest try: '
           'Black must throw in at the corner and lives by oshitsubushi. Answering the descent with the 1-4 point is a mistake '
           'that gives White a ko.',
     lines=[Line(S(SJ, 5), end='Alive (oshitsubushi).')])
note(title='Short J group: White captures the throw-in', base=(SJ, 2), pre=S(SJ, 6, upto=5), to_move=X, player=X,
     status='Alive (oshitsubushi).', prompt='After the hane, the descent and Black\'s throw-in, White captured the throw-in stone. Black to live.',
     notes='Black lives by oshitsubushi here as well.',
     lines=[Line(list(S(SJ, 6, first=6)), end='Alive (oshitsubushi).')])  # list: White 5 captured a numbered stone
for _k, _w, _e, _n in ((2, 'White blocked on top', 'Alive, about 4 points.', 'Black has (on average) 4 points of territory.'),
                       (3, 'White attached inside at the 2-2 point', 'Alive: the remaining points are miai.', 'Black answers with the hane; the two remaining points are miai.'),
                       (4, 'White descended on the left edge', 'Alive, but only 2 points.', 'The best result for White: Black has only 2 points of territory.')):
    note(title=f'Short J group: {_w}', base=(SJ, 2), pre=S(SJ, _k, upto=1), to_move=X, player=X,
         status='Alive.', prompt=f'{_w}. Black to live.', notes=_n, lines=[Line(S(SJ, _k, first=2), end=_e)])
note(title='Straight short J group', base=(SJ, 8), to_move=O, player=O,
     status='Dead if White plays first.',
     prompt='White to play and kill.',
     notes='The 1-2 placement is the eye-stealing tesuji, aiming at a snapback.',
     lines=[Line(S(SJ, 8), end='Dead.')])
note(title='Short J group with a White stone on top, Black to play', base=(SJ, 10), to_move=X, player=X,
     status='Unsettled: Black must defend.',
     prompt='Black to play and live.',
     notes='With the White stone on the top edge, Black must add a move at the 5-2 point. Otherwise White kills with the 2-2 point.',
     lines=[Line(lt(SJ, 10, 'Bb'), end='Alive.')])
note(title='Short J group with a White stone on top, White to play', base=(SJ, 10), to_move=O, player=O,
     status='Unsettled: White to play kills.',
     prompt='White to play and kill.',
     notes='The 2-2 point and the 1-2 hane reduce the corner to one eye. Black can capture the stone on the top, '
           'but it is only a false eye.',
     lines=[Line(S(SJ, 11), end='Dead: the eye on top is false.')])

# ============================ Hovercraft ============================
HC = 'Hovercraft'
note(title='Hovercraft', base=(HC, 1), to_move=O, player=X,
     status='Alive.',
     prompt='White hanes. Black to live.',
     notes='Often formed by a 3-3 invasion. Against the hane on the left, making the L+2 group saves all six stones '
           '(though White\'s other descent on top becomes sente).',
     lines=[Line(S(HC, 6), end='Alive: an L+2 group.')])
note(title='Hovercraft with a White descent, White to play', base=(HC, 7), to_move=O, player=O,
     status='Unsettled: White to play kills.',
     prompt='White to play and kill.',
     notes='The descent on the left edge changes the status from alive to unsettled. White kills with the 2-4 point and '
           'reaches a bent four in the corner.',
     lines=[Line(S(HC, 8), end='Dead: bent four in the corner.')])
note(title='Hovercraft with a White descent, Black to play', base=(HC, 7), to_move=X, player=X,
     status='Unsettled: Black to play lives.',
     prompt='Black to play and live.',
     notes='Black saves the corner by connecting at the 2-4 point.',
     lines=[Line(lt(HC, 7, 'Ba'), end='Alive.')])
JE = 'Joseki-related life-and-death example 2'
note(title='3-3 invasion corner after two Black moves on top', base=(JE, 3), to_move=X, player=X,
     status='Dead if Black plays first: cut, then the 1-2 placement.',
     prompt='Black to play and kill.',
     notes='A common 3-3 invasion shape. After Black\'s two stones on the top right, White\'s corner is no longer alive '
           'without another move. The cut and the placement kill.',
     sources=[JE, 'Trick play example 5'],
     lines=[Line(S(JE, 4), end='Dead.')])
note(title='3-3 invasion corner after two Black moves on top: White ataris from above', base=(JE, 3), pre=S(JE, 5, upto=2),
     to_move=X, player=X, status='Dead.', prompt='Black cut, and White played atari from the top edge. Black to play and kill.',
     notes='The 2-1 placement still kills.', sources=[JE, 'Trick play example 5'],
     lines=[Line(S(JE, 5, first=3), end='Dead.')])

# ============================ Rectangular six ============================
RS = 'Rectangular six in the corner'
note(title='Rectangular six, no outside liberties, Black to play', base=(RS, 1), to_move=X, player=X,
     status='Unsettled: Black lives at the 2-2 or 1-2 point.',
     prompt='Black to play and live.',
     notes='Either point lives with 5 points of territory.',
     lines=[Line(lt(RS, 1, 'Ba'), end='Alive.'), Line(lt(RS, 1, 'Bb'), end='Alive.')])
note(title='Rectangular six, no outside liberties, White to play', base=(RS, 1), to_move=O, player=O,
     status='Unsettled: White kills unconditionally.',
     prompt='White to play and kill.',
     notes='After the 2-2 placement and the 2-1 point, Black cannot play either remaining point because of a shortage of liberties.',
     lines=[Line(S(RS, 2), end='Dead.')])
note(title='Rectangular six, one outside liberty', base=(RS, 3), to_move=O, player=O,
     status='Approach ko if White plays first.',
     prompt='White to play: get the best result.',
     notes='The 1-2 point is vital. Black\'s throw-in at the corner is necessary (otherwise White gets a bent four). '
           'White must win the ko twice; Black only once. The 2-2 placement fails because Black is not in atari.',
     lines=[Line(S(RS, 4), end='Approach ko.')])
note(title="Rectangular six, one outside liberty: Black's best resistance", base=(RS, 3), pre=S(RS, 4, upto=1), to_move=X, player=X,
     status='Approach ko: the best Black can do.', prompt='White played the vital point. Black to play: get a ko.',
     notes="Black's throw-in is necessary: if White gets to play there, she makes a bent four in the corner.",
     lines=[Line(S(RS, 4, first=2), end='Approach ko.')])
note(title='Rectangular six, two outside liberties', base=(RS, 7), to_move=O, player=X,
     status='Alive, even if White plays first.',
     prompt='White attacks. Black to live.',
     notes='The one-liberty attack no longer works: Black plays oshitsubushi at the 2-3 point, and White cannot connect at the corner.',
     lines=[Line(S(RS, 8), end='Alive (oshitsubushi).')])
note(title='Weak rectangular six, Black to play', base=(RS, 12), to_move=X, player=X,
     status='Alive if Black plays first.',
     prompt='Black to play and live.',
     notes='The White stone at the corner of the shape creates a weakness. Black lives at the 1-2 point.',
     lines=[Line(mv('B', 'ab'), end='Alive.')])
note(title='Weak rectangular six, White to play', base=(RS, 12), to_move=O, player=O,
     status='Ko if White plays first (White takes first).',
     prompt='White to play: get the best result.',
     notes='The weak connection lets White make a ko with the 1-2 point.',
     lines=[Line(S(RS, 12), end='Ko.')])
note(title="Weak rectangular six: Black's best resistance", base=(RS, 12), pre=S(RS, 12, upto=1), to_move=X, player=X,
     status='Ko: the best Black can do.', prompt='White played the 1-2 point on the left. Black to play: get a ko.',
     notes='White takes the ko first; Black resists to reach it.',
     lines=[Line(S(RS, 12, first=2), end='Ko.')])
RL = 'Rectangular six with leg in the corner'
note(title='Rectangular six with a leg, White to play', base=(RL, 1), to_move=O, player=O,
     status='Ko if White plays first.',
     prompt='White to play: get the best result.',
     notes='Between the walkie-talkie seven and the rectangular six. The 1-3 point is the right start; '
           'the 2-2 placement lets Black live with correct play.',
     lines=[Line(S(RL, 2), end='Ko.')])
note(title='Rectangular six with a leg, Black to play', base=(RL, 1), to_move=X, player=X,
     status='Alive if Black plays first.',
     prompt='Black to play and live.',
     notes='Black plays the 2-2 or 1-2 point; then only the hane-connect endgame remains.',
     lines=[Line(lt(RL, 1, 'Bb'), end='Alive.'), Line(lt(RL, 1, 'Bc'), end='Alive.')])

# ============================ Corner shapes (overview page) ============================
CS = 'Corner shapes'
note(title='Tripod group with an extra leg', base=(CS, 7), to_move=O, player=O,
     status='Ko if White plays first.',
     prompt='White to play: get a ko.',
     notes='Bigger than the tripod group but weaker. Formed when a tripod group exchanges the hane on top.',
     lines=[Line(lt(CS, 7, 'Wa', 'Bb', 'Wc'), end='Ko.')])
note(title="Tripod group with an extra leg: Black's best resistance", base=(CS, 7), pre=lt(CS, 7, 'Wa'), to_move=X, player=X,
     status='Ko: the best Black can do.', prompt='White blocked on the left. Black to play: get a ko.',
     notes='White a, Black b, White c gives a ko.',
     lines=[Line(list(lt(CS, 7, 'Bb', 'Wc')), end='Ko.')])
note(title='Short J group with an extra leg', base=(CS, 11), to_move=O, player=O,
     status='Ko if White plays first.',
     prompt='White to play: get a ko.',
     notes='Also called the little pig\'s snout. Like the tripod with an extra leg, the extra stone makes it weaker.',
     lines=[Line(lt(CS, 11, 'Wa'), end='Ko.')])
note(title='Weak carpenter\'s square (White at the corner), Black to play', base=(CS, 14), to_move=X, player=X,
     status='Unsettled: Black lives only at the vital point.',
     prompt='Black to play and live.',
     notes='Without the connection at the corner of the shape, Black must take the 2-2 point. White kills with almost any move.',
     lines=[Line(lt(CS, 14, 'Ba'), end='Alive.')])
note(title='Five stones on the second line, White to play', base=(CS, 15), to_move=O, player=O,
     status='Unsettled: White lives at the 5-1 point.',
     prompt='White to play and live.',
     notes='Five stones on the second line in the corner live or die by sente. Shorter groups are dead, longer ones alive.',
     lines=[Line(lt(CS, 15, 'Wa'), end='Alive.')])
note(title='Five stones on the second line, Black to play', base=(CS, 15), to_move=X, player=X,
     status='Unsettled: Black kills at the 5-1 point.',
     prompt='Black to play and kill.',
     notes='Five stones on the second line in the corner live or die by sente. Shorter groups are dead, longer ones alive.',
     lines=[Line(lt(CS, 15, 'Ba'), end='Dead.')])
note(title='Bent five on the second line, White to play', base=(CS, 16), to_move=O, player=O,
     status='Unsettled: White lives at the 5-1 point.',
     prompt='White to play and live.',
     notes='The same point is vital for both sides.',
     lines=[Line(lt(CS, 16, 'Wa'), end='Alive.')])
note(title='Bent five on the second line, Black to play', base=(CS, 16), to_move=X, player=X,
     status='Unsettled: Black kills at the 5-1 point.',
     prompt='Black to play and kill.',
     notes='The same point is vital for both sides.',
     lines=[Line(lt(CS, 16, 'Ba'), end='Dead.')])
note(title='Bent five on the second line (corner hook)', base=(CS, 17), to_move=O, player=O,
     status='Unsettled: White must live at the 1-1 point.',
     prompt='White to play and live.',
     notes='Other moves let Black kill. Black kills with the 1-1 point or either first-line hane.',
     lines=[Line(lt(CS, 17, 'Wa'), end='Alive.')])
note(title='Bent four in the corner, Black to play', base=(CS, 20), to_move=X, player=X,
     status='Black lives unconditionally at the vital point.',
     prompt='Black to play and live.',
     notes='The 1-2 point is vital for both sides.',
     lines=[Line(lt(CS, 20, 'Ba'), end='Alive.')])
note(title='Bent four in the corner, White to play', base=(CS, 20), to_move=O, player=O,
     status='Ko (if Black has fewer than two outside liberties).',
     prompt='White to play: get a ko.',
     notes='Under Japanese rules a group that can be reduced to a bent four in the corner, surrounded by live groups, is dead.',
     lines=[Line(lt(CS, 20, 'Wa'), end='Ko.')])
note(title='Bulky five in the corner, Black to play', base=(CS, 24), to_move=X, player=X,
     status='Unsettled: Black lives at the vital point.',
     prompt='Black to play and live.',
     notes='No different from the ordinary bulky five. The 1-1 point is a mistake: it makes a twisted four in the corner.',
     lines=[Line(lt(CS, 24, 'Ba'), end='Alive.')])
note(title='Bulky five in the corner, White to play', base=(CS, 24), to_move=O, player=O,
     status='Unsettled: White kills at the vital point.',
     prompt='White to play and kill.',
     notes='No different from the ordinary bulky five.',
     lines=[Line(lt(CS, 24, 'Wa'), end='Dead.')])
note(title='Gun six', base=(CS, 27), to_move=O, player=O,
     status='Seki if White plays first (no outside liberties).',
     prompt='White to play: make seki.',
     notes='Any of the three points next to the corner gives seki.',
     lines=[Line(mv('W', 'ba'), end='Seki.'), Line(mv('W', 'ab'), end='Seki.'), Line(mv('W', 'bb'), end='Seki.')])
note(title='Claw hammer six', base=(CS, 28), to_move=O, player=O,
     status='Seki if White plays first (no outside liberties).',
     prompt='White to play: make seki.',
     notes='After the third move, Black playing the remaining point inside would be self-atari.',
     lines=[Line(lt(CS, 28, 'Wa', 'Bb', 'Wc'), end='Seki.')])
note(title='Big P, White to play', base=(CS, 29), to_move=O, player=O,
     status='Seki or ko for Black if White plays first.',
     prompt='White to play: spoil the corner.',
     notes='It looks like six points of territory, but after White\'s 1-2 point Black gets only seki or ko.',
     lines=[Line(lt(CS, 29, 'Wa'), end='Black can only get seki or ko.')])
note(title='Big P, Black to play', base=(CS, 29), to_move=X, player=X,
     status='Black secures 5 points of territory.',
     prompt='Black to play: secure the corner.',
     notes='The 1-2 point is preferred because it leaves no ko threats; the two other points inside also work.',
     lines=[Line(lt(CS, 29, 'Ba'), end='Alive, no ko threats left.'), Line(mv('B', 'bb'), end='Alive.'), Line(mv('B', 'ac'), end='Alive.')])
note(title='Bulky seven in the corner', base=(CS, 31), to_move=X, player=X,
     status='Black secures 6 points at the vital point.',
     prompt='Black to play: secure the corner.',
     notes='If White plays first, it becomes seki or a ten-thousand-year ko.',
     lines=[Line(lt(CS, 31, 'Ba'), end='Six points of territory.')])
note(title='Walkie-talkie eight in the corner', base=(CS, 35), to_move=X, player=X,
     status='Black secures 7 points.',
     prompt='Black to play: secure the corner.',
     notes='If White plays first, she can make seki in gote. A Black stone in place of the White stone at the corner of the shape '
           'would make it alive with 8 points.',
     lines=[Line([('X', p)], end='Seven points of territory.') for p in sorted(
         q for q, lab in cells(CS, 35).items() if lab == 'a')])
note(title='Bulky nine in the corner', base=(CS, 37), to_move=O, player=O,
     status='Seki if White plays first.',
     prompt='White to play: make seki.',
     notes='',
     lines=[Line(lt(CS, 37, 'Wa'), end='Seki.')])
note(title='Four plus five', base=(CS, 38), to_move=O, player=X,
     status='Alive with territory: White cannot make seki.',
     prompt='White attacks. Black to answer.',
     notes='Against White\'s 1-4 point Black answers at the 2-3 point; against anything else, Black plays the 1-4 point.',
     lines=[Line(lt(CS, 38, 'Wa', 'Bb'), end='Alive with territory.')])
note(title='Bulky ten in the corner', base=(CS, 39), to_move=O, player=O,
     status='Seki or ko if White plays first.',
     prompt='White to play: spoil the corner.',
     notes='Even ten spaces in the corner are not alive with territory.',
     lines=[Line(lt(CS, 39, 'Wa'), end='Seki or ko.')])
note(title='Staircase ten', base=(CS, 40), to_move=O, player=O,
     status='Seki if White plays first.',
     prompt='White to play: make seki.',
     notes='After White\'s 2-2 point, the 1-3 and 3-1 points are miai.',
     lines=[Line(lt(CS, 40, 'Wa'), end='Seki: the two remaining points are miai.')])
note(title='Eleven spaces in the corner', base=(CS, 41), to_move=O, player=O,
     status='Not Black\'s area if White plays first.',
     prompt='White to play: spoil the corner.',
     notes='The 2-2 point is vital.',
     lines=[Line(mv('W', 'bb'), end='Black\'s corner is not area.')])
note(title='Twelve spaces in the corner', base=(CS, 42), to_move=O, player=X,
     status='Alive with territory.',
     prompt='White attacks. Black to answer.',
     notes='Closed corner shapes of twelve or more spaces, without cutting points or enemy stones inside, are alive with territory. '
           'The two central points are miai.',
     lines=[Line(lt(CS, 42, 'Wa', 'Bb'), end='Alive.')])
note(title='Twelve spaces in the corner: the other central point', base=(CS, 42), pre=lt(CS, 42, 'Wb'), to_move=X, player=X,
     status='Alive with territory.', prompt='White played the other central point. Black to answer.',
     notes='The two central points are miai.', lines=[Line(list(lt(CS, 42, 'Ba')), end='Alive.')])

# ============================ L+2 groups ============================
L2 = 'L+2 group'
note(title='L+2 group', base=(L2, 1), to_move=O, player=X,
     status='Alive.',
     prompt='White attacks. Black to live.',
     notes='Against a hane from the short side, defend at the 1-2 point; from the long side, at the 2-2 point. '
           'Answering the short-side hane at the 2-2 point only gives seki.',
     lines=[Line(S(L2, 2), end='Alive: two sure eyes.')])
for _k, _w, _e, _n in ((4, 'White played the hane from the long side, on top', 'Alive: two sure eyes.',
                        'Against the hane from the long side, defend at the 2-2 point.'),
                       (8, 'White played inside at the 1-2 point on the left', 'Alive.', 'An attack from within.'),
                       (9, 'White played inside at the 1-2 point on top', 'Alive.', 'An attack from within.'),
                       (10, 'White played inside at the 1-3 point on the left', 'Alive: the two remaining points are miai.', 'An attack from within.'),
                       (11, 'White played inside at the 2-2 point', 'Alive: the two remaining points are miai.', 'An attack from within.')):
    note(title=f'L+2 group: {_w}', base=(L2, 1), pre=S(L2, _k, upto=1), to_move=X, player=X,
         status='Alive.', prompt=f'{_w}. Black to live.', notes=_n, lines=[Line(S(L2, _k, first=2), end=_e)])
note(title='L+2 group with a weak leg', base=(L2, 13), to_move=O, player=O,
     status='Ko (a two-stage ko) if White plays first.',
     prompt='White to play: get a ko.',
     notes='Black cannot atari at the 3-1 point because of a shortage of liberties.',
     lines=[Line(S(L2, 14), end='Two-stage ko.')])
note(title="L+2 group with a weak leg: Black's best resistance", base=(L2, 13), pre=S(L2, 14, upto=1), to_move=X, player=X,
     status='Two-stage ko: the best Black can do.', prompt='White played the hane on the top edge. Black to play: get a ko.',
     notes='Black cannot play atari on the inside because of a shortage of liberties.',
     lines=[Line(S(L2, 14, first=2), end='Two-stage ko.')])
note(title='L+2 group with a weak leg (missing corner stone)', base=(L2, 15), to_move=O, player=O,
     status='Ko if White plays first.',
     prompt='White to play: get a ko.',
     notes='Black\'s 1-2 and 2-1 replies are best. Black then plays forcing moves before fighting the ko.',
     lines=[Line(S(L2, 16), end='Ko.')])
note(title="L+2 group with a weak leg (missing corner stone): Black's best resistance", base=(L2, 15), pre=S(L2, 16, upto=1), to_move=X, player=X,
     status='Ko: the best Black can do.', prompt='White played the 1-3 point on the left. Black to play: get a ko.',
     notes="Sensei's Library: this is Black's best response.",
     lines=[Line(S(L2, 16, first=2), end='Ko.')])
LD = 'L+2 group with descent'
note(title='L+2 group with a short-side descent', base=(LD, 1), to_move=X, player=X,
     status='Two-stage ko if Black plays first.',
     prompt='Black to play: get the best result.',
     notes='The descent spoils the L+2 group. The 2-2 then 1-3 tesuji leads to a two-stage ko with correct play by White; '
           'White\'s atari on the inside is a mistake that dies. White\'s 1-3 answer gives a direct ko with Black taking first.',
     lines=[Line(S(LD, 2), S(LD, 4, first=4), checks=[(1, LD, 4)], end='Two-stage ko.')])
note(title='L+2 group with a short-side descent: White answers the 2-2 point', base=(LD, 1), pre=S(LD, 2, upto=1), to_move=O, player=O, status='Two-stage ko with correct play.', prompt='Black played the 2-2 point. White to play: get the best result.', notes="The 2-1 point is best; the 1-3 point gives a direct ko with Black taking first. Later, White's atari on the inside dies; the descent on top makes a two-stage ko.",
     lines=[Line(S(LD, 2, first=2), S(LD, 4, first=4), checks=[(1, LD, 4)], end='Two-stage ko.')])
note(title="L+2 group with a short-side descent: White's 1-3 answer", base=(LD, 1), pre=S(LD, 6, upto=2), to_move=X, player=X, status='Direct ko, Black takes first.', prompt='White answered at the 1-3 point. Black to play: get the best result.', notes="White's 1-3 answer is inferior to the 2-1 point. Black's next move is the only one that avoids seki.",
     lines=[Line(S(LD, 6, first=3), end='Direct ko, Black takes first.')])
note(title="L+2 group with a short-side descent: White's inside atari", base=(LD, 1), pre=S(LD, 2) + S(LD, 3, first=4, upto=4), to_move=X, player=X, status='Dead: White is short of liberties.', prompt='White played atari on the inside. Black to play and kill.', notes="White's atari is a mistake: because of a shortage of liberties, White cannot stop Black connecting at the end.",
     lines=[Line(S(LD, 3, first=5), end='White is dead.')])
J1 = 'J+1 group'
note(title='J+1 group', base=(J1, 1), to_move=X, player=O,
     status='Alive.',
     prompt='Black attacks. White to live.',
     notes='The J+1 group on its own is unconditionally alive, as long as White answers each attack.',
     lines=[Line(S(J1, 2), end='Alive.')])
for _k, _w in ((3, 'the 2-3 point'), (4, 'the 2-2 point')):
    note(title=f'J+1 group: Black places at {_w}', base=(J1, 1), pre=S(J1, _k, upto=1), to_move=O, player=O,
         status='Alive.', prompt=f'Black placed inside at {_w}. White to live.', notes='The placement does not work if White answers correctly.',
         lines=[Line(S(J1, _k, first=2), end='Alive.')])
note(title='J+1 group with a descent, Black to play', base=(J1, 8), to_move=X, player=X,
     status='Dead if Black plays first.',
     prompt='Black to play and kill.',
     notes='The throw-in then the placement turn the corner into a bent four in the corner.',
     lines=[Line(S(J1, 9), end='Dead: bent four in the corner.')])
note(title='J+1 group with a descent, White to play', base=(J1, 8), to_move=O, player=O,
     status='White must defend: the descent is sente.',
     prompt='White to play and live.',
     notes='White needs a move at the 1-2 point.',
     lines=[Line(lt(J1, 8, 'Wa'), end='Alive.')])

# ============================ Long L groups ============================
LL = 'Long L group'
note(title='Long L group, no outside liberties', base=(LL, 2), to_move=O, player=O,
     status='Ten-thousand-year ko if White plays first.',
     prompt='White to play: get the best result.',
     notes='White\'s best attack makes a ten-thousand-year ko. Black should not take the ko at the 1-4 point: '
           'that makes a direct ko instead, which is worse for Black.',
     lines=[Line(S(LL, 3), end='Ten-thousand-year ko.')])
note(title="Long L group, no outside liberties: Black's last answer", base=(LL, 2), pre=S(LL, 3, upto=5), to_move=X, player=X, status='Ten-thousand-year ko with the right answer.', prompt='Black to play: get the best result.', notes='Taking the ko at the 1-4 point makes a direct ko instead, which is worse for Black.',
     lines=[Line(S(LL, 3, first=6), end='Ten-thousand-year ko.')])
note(title='Long L group with a hane on top', base=(LL, 5), to_move=O, player=O,
     status='Ten-thousand-year ko if White plays first.',
     prompt='White to play: get the best result.',
     notes='The usual 2-2 clamp fails: Black lives at the 2-3 point and White cannot bridge under. '
           'White starts from the 1-4 point instead.',
     lines=[Line(S(LL, 6), end='Ten-thousand-year ko.')])
note(title="Long L group with a hane on top: Black's best resistance", base=(LL, 5), pre=S(LL, 6, upto=1), to_move=X, player=X,
     status='Ten-thousand-year ko: the best Black can do.', prompt='White played the 1-4 point on the left. Black to play: get a ko.',
     notes='White can still get a ten-thousand-year ko, but the sequence differs from the long L group without the hane.',
     lines=[Line(S(LL, 6, first=2), end='Ten-thousand-year ko.')])
note(title='Long L group with an outside liberty', base=(LL, 8), to_move=O, player=X,
     status='Alive (at worst gote seki).',
     prompt='White attacks. Black to live.',
     notes='The key move is the 1-3 point, aiming at the 1-2 point. If White ataris, Black sacrifices another stone '
           'and takes back; the extra liberty makes the difference.',
     lines=[Line(S(LL, 9), S(LL, 11, first=5, at={8: 'B6'}), S(LL, 12, first=9), checks=[(2, LL, 12)], end='Alive: White is caught in a connect-and-die.')])
note(title='Long L group with an outside liberty: White descends', base=(LL, 8), pre=S(LL, 9) + S(LL, 10, first=5, upto=5), to_move=X, player=X, status='Gote seki for Black: as good as alive.', prompt='White descended on the edge. Black to live.', notes='Against this answer Black gets a gote seki, which counts as alive in life-and-death terms.',
     lines=[Line(S(LL, 10, first=6), end='Seki (as good as alive).')])
note(title='Long L group with an outside liberty: White captures above', base=(LL, 8), pre=S(LL, 9) + S(LL, 11, first=5, at={8: 'B6'}) + S(LL, 13, first=9, upto=9), to_move=X, player=X, status='Alive: White cannot start a ko.', prompt='Black to live.', notes='The extra liberty tells: after this, Black is unconditionally alive.',
     lines=[Line(S(LL, 13, first=10), end='Alive.')])
note(title='Long L group after a White descent on top', base=(LL, 15), to_move=O, player=O,
     status='Dead if White plays first: Black must answer the descent.',
     prompt='White to play and kill.',
     notes='Black\'s attempt at a ko lacks liberties. The 2-2 point can also be played at the 2-3 point.',
     lines=[Line(S(LL, 16), end='Dead.')])
note(title='Long L group after a White descent on the left', base=(LL, 19), to_move=O, player=O,
     status='Dead if White plays first.',
     prompt='White to play and kill.',
     notes='Shortage of liberties again: Black cannot play the 1-3 point at the end.',
     lines=[Line(S(LL, 20), end='Dead.')])
TK = 'Ten Thousand Year Ko'
note(title='Ten-thousand-year ko', base=(TK, 1), to_move=O, player=X,
     status='Ten-thousand-year ko: whoever converts it lets the other side take first. Often seki.',
     prompt='White converts to a direct ko. Black to respond.',
     notes='White cannot fill the ko herself (she would die as a bulky five). If neither side fights, it is seki at the end. '
           'The ko usually favours the side with fewer stones in it.',
     lines=[Line(S(TK, 2), end='Direct ko, Black took first.')])

# ============================ Other shapes ============================
FS = 'Flying Saucer Shape'
note(title='Flying saucer shape', base=(FS, 1), to_move=X, player=O,
     status='Dead.',
     prompt='Black tries to live. Kill as White.',
     notes='Black is blocked on the second line at both ends, the weak points are occupied, and the blocking stones are '
           'connected. The circled liberties do not matter.',
     lines=[Line(S(FS, 2), end='Dead.')])
note(title='Flying saucer shape: Black extends on the first line', base=(FS, 1), pre=S(FS, 3, upto=3), to_move=O, player=O,
     status='Dead.', prompt='Black played on the first line, White played inside on the second line, and Black extended along the first line. Kill as White.',
     notes='Black ends up with a three-point big eye with White already on the vital point.',
     lines=[Line(S(FS, 3, first=4), end='Dead.')])
note(title='Flying saucer shape: Black fills a second-line point', base=(FS, 1), pre=S(FS, 4, upto=1), to_move=O, player=O,
     status='Dead.', prompt='Black played the left of the two inside points on the second line. Kill as White.',
     notes='Black is left with a shape like six on the second row, which is dead.',
     lines=[Line(S(FS, 4, first=2), end='Dead.')])
note(title='Flying saucer shape: Black plays the first-line point at the end', base=(FS, 1), pre=S(FS, 5, upto=1), to_move=O, player=O,
     status='Dead.', prompt='Black played the first-line point at the left end. Kill as White.',
     notes='Either White answer kills; one of them reverts to an earlier attempt.',
     lines=[Line(S(FS, 5, first=2), end='Dead.'), Line(S(FS, 7, first=2), end='Dead.')])
note(title='Flying saucer shape: Black plays the first-line point at the end, then next to White', base=(FS, 1), pre=S(FS, 6, upto=3),
     to_move=O, player=O, status='Dead.',
     prompt='Black played the first-line point at the left end, White answered on the first line, and Black played next to White\'s stone. Kill as White.',
     notes='White still reduces Black to one eye.',
     lines=[Line(S(FS, 6, first=4), end='Dead.')])
CF = 'Comb Formation'
note(title='Broken comb formation in the corner, Black to play', base=(CF, 2), to_move=X, player=X,
     status='Alive if Black plays first.',
     prompt='Black to play and live.',
     notes='Also called the weak rectangular six in the corner. Black lives at the 2-1 point.',
     lines=[Line([('X', p) for c, p in S(CF, 2, upto=1)], end='Alive.')])
note(title='Broken comb formation in the corner, White to play', base=(CF, 2), to_move=O, player=O,
     status='Ko if White plays first.',
     prompt='White to play: get a ko.',
     notes='The cutting point gives White a ko.',
     lines=[Line(S(CF, 2), end='Ko.')])
note(title="Broken comb formation in the corner: Black's best resistance", base=(CF, 2), pre=S(CF, 2, upto=1), to_move=X, player=X,
     status='Ko: the best Black can do.', prompt='White played the 1-2 point on top. Black to play: get a ko.',
     notes='With White first, it is ko.',
     lines=[Line(S(CF, 2, first=2), end='Ko.')])
CQ = "Carpenter's Square"
note(title='Carpenter\'s square, White to play', base=(CQ, 1), to_move=O, player=O,
     status='Ko if White plays first.',
     prompt='White to play: get a ko.',
     notes='The 2-2 placement is basic: it works even with outside liberties or a hane. Black must attach on the first line. '
           'The clamp also makes a ko (a throw-in ko with White taking first); Black\'s natural-looking 1-3 point there is a mistake. '
           'The 2-1 point is a trick play.',
     lines=[Line(S(CQ, 2), S(CQ, 3), checks=[(1, CQ, 3)], end='Ko.'),
            Line(S(CQ, 5), end='Throw-in ko, White takes first.')])
note(title="Carpenter's square: Black's best resistance to the 2-2 placement", base=(CQ, 1), pre=S(CQ, 2, upto=1), to_move=X, player=X,
     status='Ko: the best Black can do.', prompt='White placed at the 2-2 point. Black to play: get a ko.',
     notes='Black must attach on the first line. As White reduces the eye space, the only way left for Black to live is a ko.',
     lines=[Line(S(CQ, 2, first=2), S(CQ, 3), checks=[(1, CQ, 3)], end='Ko.')])
note(title='Carpenter\'s square: Black answers the clamp', base=(CQ, 1), pre=S(CQ, 5, upto=3), to_move=X, player=X,
     status='Throw-in ko, White takes first.',
     prompt='White clamped. Black to play: get the best result.',
     notes='The 2-3 point is the only defence leading to ko. The natural-looking 1-3 point dies.',
     sources=[CQ], lines=[Line(S(CQ, 5, first=4), end='Throw-in ko, White takes first.')])
note(title='Carpenter\'s square: the clamp, Black\'s 1-3 mistake', base=(CQ, 1), pre=S(CQ, 6, upto=4), to_move=O, player=O,
     status='Dead (unless Black can escape on the outside).',
     prompt='Black answered the clamp at the 1-3 point. White to play and kill.',
     notes='After White\'s 5, Black cannot play the 2-3 point. The result depends on whether Black can escape outside.',
     sources=[CQ], lines=[Line(S(CQ, 6, first=5), end='Dead (unless Black can escape on the outside).')])
note(title='Carpenter\'s square, Black to play', base=(CQ, 1), to_move=X, player=X,
     status='Alive if Black plays first.',
     prompt='Black to play and live.',
     notes='Almost any move lives. The 2-2 point is usual: it makes both of White\'s hanes gote in the endgame.',
     lines=[Line(lt(CQ, 1, 'Ba'), end='Alive.')])
note(title='Carpenter\'s square, one outside liberty', base=(CQ, 8), to_move=O, player=O,
     status='Ko if White plays first.',
     prompt='White to play: get a ko.',
     notes='The basic method fails with an outside liberty: Black squeezes after the ko. White sets up the ko differently. '
           'Black\'s atari at the 1-3 point instead of the 2-3 point dies.',
     lines=[Line(S(CQ, 8), end='Ko.')])
note(title='Carpenter\'s square, one outside liberty: Black\'s answer', base=(CQ, 8), pre=S(CQ, 8, upto=3), to_move=X, player=X,
     status='Ko: Black\'s 2-3 point is forced.',
     prompt='Black to play: get the best result.',
     notes='The atari at the 1-3 point instead dies.',
     sources=[CQ], lines=[Line(S(CQ, 8, first=4), end='Ko.')])
note(title='Carpenter\'s square, one outside liberty: Black\'s 1-3 atari', base=(CQ, 8), pre=S(CQ, 8, upto=3) + S(CQ, 9, upto=1),
     to_move=O, player=O, status='Dead if White plays correctly.',
     prompt='Black played atari at the 1-3 point. White to play and kill.',
     notes='Black\'s atari at the 1-3 point is a mistake; the 2-3 point was forced.',
     sources=[CQ], lines=[Line(S(CQ, 9, first=2), end='Dead.')])
note(title='Carpenter\'s square with one hane', base=(CQ, 12), to_move=O, player=O,
     status='Ko if White plays first.',
     prompt='White to play: get a ko.',
     notes='White again plays the 2-2 point. If Black answers at the 1-2 point, White extends toward the hane: direct ko.',
     lines=[Line(S(CQ, 13), end='Ko.')])
note(title="Carpenter's square with one hane: Black's best resistance", base=(CQ, 12), pre=S(CQ, 13, upto=1), to_move=X, player=X,
     status='Ko: the best Black can do.', prompt='White placed at the 2-2 point. Black to play: get a ko.',
     notes='Black can answer at either of two points. One gives a ko as with one outside liberty; against the other, White extends toward the hane for a direct ko.',
     lines=[Line(S(CQ, 13, first=2), end='Ko.'), Line(S(CQ, 14, first=2), end='Direct ko.')])
note(title="Carpenter's square with one hane: Black's 1-2 answer", base=(CQ, 12), pre=S(CQ, 14, upto=2), to_move=O, player=O, status='Direct ko if White plays correctly.', prompt='Black answered at the 1-2 point. White to play: get a ko.', notes='White extends toward the hane.',
     lines=[Line(S(CQ, 14, first=3), end='Direct ko.')])
note(title='Carpenter\'s square with one hane and one liberty', base=(CQ, 15), to_move=O, player=O,
     status='A very indirect ko if White plays first.',
     prompt='White to play: get the best result.',
     notes='From the book Life and Death. Neither player has a strong incentive to make the next move.',
     lines=[Line(S(CQ, 15), end='Indirect ko.')])

# ============================ Pages added later ============================
BF = 'Bent four in the corner'
note(title='Bent four in the corner, fewer than two outside liberties', base=(BF, 3), to_move=X, player=X,
     status='Ko (Black to play starts it at the vital point).',
     prompt='Black to play: get a ko.',
     notes='White cannot play oshitsubushi at the 1-3 point because it would be self-atari, so the group\'s fate is decided by a ko. '
           'With one outside liberty Black later finishes by making a bent three inside; with none, by capturing everything.',
     lines=[Line(S(BF, 4), end='Ko.')])
note(title="Bent four in the corner, fewer than two outside liberties: White's best resistance", base=(BF, 3), pre=S(BF, 4, upto=1),
     to_move=O, player=O, status='Ko: the best White can do.', prompt='Black played the vital point. White to play: get a ko.',
     notes='White answers with atari, and Black starts the ko. White cannot play oshitsubushi because it would be self-atari.',
     lines=[Line(S(BF, 4, first=2), end='Ko.')])
note(title='Bent four in the corner, two outside liberties', base=(BF, 7), to_move=X, player=O,
     status='Alive: White crushes the ko with oshitsubushi.',
     prompt='Black attacks. White to live.',
     notes='With two or more outside liberties White can play the atari on the inside, because Black cannot take back.',
     lines=[Line(S(BF, 7), S(BF, 8, first=5), checks=[(1, BF, 8)], end='Alive: White captures two stones.')])
note(title='Avoiding the bent four in the corner', base=(BF, 12), to_move=X, player=X,
     status='Alive with four points if Black plays the 5-1 point.',
     prompt='Black to play and live.',
     notes='Playing on the left side lives too, but costs two points; a move at the corner would make a bent four in the corner.',
     lines=[Line(S(BF, 12), end='Alive with four points.')])
for k, t in ((13, '1'), (14, '2'), (15, '3')):
    note(title=f'Bent four that is not in the corner {t}', base=(BF, k), to_move=O, player=X,
         status='Alive: the two remaining points are miai.',
         prompt='White attacks. Black to live.',
         notes='A bent four shape that happens to sit in the corner, but not the "bent four in the corner" of the proverb.',
         lines=[Line(lt(BF, k, 'Wa', 'Bb'), end='Alive.')])
    note(title=f'Bent four that is not in the corner {t}: the other point', base=(BF, k), pre=lt(BF, k, 'Wb'), to_move=X, player=X,
         status='Alive: the two remaining points are miai.', prompt='White played one of the two remaining points. Black to live.',
         notes='Black takes the other one.', lines=[Line(list(lt(BF, k, 'Ba')), end='Alive.')])
BD = 'Bent four in the corner is dead'
note(title='Bent four in the corner is dead (first precursor)', base=(BD, 4), to_move=X, player=X,
     status='Dead under Japanese rules: Black can always win the ko.',
     prompt='Outside liberties filled, no White ko threats. Black to kill.',
     notes='White cannot play inside without dying, so Black waits until the end, fills the outside liberties, removes White\'s ko '
           'threats, reduces the eye to the L-shaped bent four, and starts the ko. White has no threat, so Black captures.',
     lines=[Line(S(BD, 5), S(BD, 6, first=3), [('O', None)], lt(BD, 6, 'Ba'), checks=[(1, BD, 6)], end='Dead.')])
note(title='Bent four in the corner is dead (second precursor)', base=(BD, 7), to_move=X, player=X,
     status='Dead under Japanese rules: Black can always win the ko.',
     prompt='Outside liberties filled, no White ko threats. Black to kill.',
     notes='Same procedure as the first precursor: fill the liberties, remove the threats, then start the ko.',
     lines=[Line(S(BD, 8), end='Ko started; White has no threat.')])
note(title='Bent four in the corner with an extra Black stone', base=(BD, 9), to_move=O, player=O,
     status='Alive (with two or more outside liberties).',
     prompt='White to play and live.',
     notes='The extra Black stone, or playing it too early, lets White capture and then live with oshitsubushi.',
     lines=[Line(S(BD, 10), S(BD, 11, first=2), checks=[(1, BD, 11)], end='Alive (oshitsubushi).')])
for k, (pg, tm, pl, st, pr, nt_) in enumerate([
        ('Bent four in the corner exercises _ Solution 1', X, X, 'Alive if Black plays the 2-1 point.', 'Black to play and live.',
         'A solid eye on the edge leaves the two other points miai. The 1-3 point instead lets White start a ko.'),
        ('Bent four in the corner exercises _ Solution 2', X, X, 'Alive if Black plays the 1-1 point.', 'Black to play and live.',
         'The corner point makes the two remaining points miai; White cannot start a ko because Black just captures.'),
        ('Bent four in the corner exercises _ Solution 3', O, O, 'Dead if White plays the 2-1 point.', 'White to play and kill.',
         'The vital point kills unconditionally. If Black tries to extend, White seals him in and reduces him to a bent four.'),
        ('Bent four in the corner exercises _ Solution 4', X, X, 'Alive if Black plays the 2-1 point.', 'Black to play and live.',
         'A certain eye first; if White blocks the second, Black extends along the side.')], 1):
    note(title=f'Bent four exercise {k}', base=(pg, 1), to_move=tm, player=pl, status=st, prompt=pr, notes=nt_,
         sources=[pg, 'Bent four in the corner exercises'],
         lines=[Line(S(pg, 1), end='Correct.')])
BX = 'Bent four in the corner exercises _ Solution 3'
note(title='Bent four exercise 3: Black tries to extend', base=(BX, 1), pre=S(BX, 2, upto=2), to_move=O, player=O,
     status='Dead.', prompt='After White\'s vital point, Black tried to extend. White to play and kill.',
     notes='White seals Black in and reduces him to a bent four in the corner.',
     sources=[BX, 'Bent four in the corner exercises'], lines=[Line(S(BX, 2, first=3), end='Dead.')])
BS = 'Bulky Seven'
note(title='Bulky seven on the side', base=(BS, 1), to_move=O, player=O,
     status='Dead if White plays first: the group is not solidly connected.',
     prompt='White to play and kill.',
     notes='White strikes the centre of the shape. From Kageyama\'s Lessons in the Fundamentals of Go. '
           'Playing first at the other point lets Black make a ko.',
     lines=[Line(S(BS, 1), end='Dead.')])
note(title='Bulky seven on the side: Black answers on the first line', base=(BS, 1), pre=S(BS, 1, at={2: 'W3'}, upto=2), to_move=O, player=O,
     status='Dead.', prompt='White struck the centre, and Black answered on the first line. White to play and kill.',
     notes='White plays on the other side, and Black still cannot make two eyes.',
     lines=[Line(list(S(BS, 1, at={3: 'a'}, first=3)), end='Dead.')])
BC = 'Bulky seven in the corner'
note(title='Bulky seven in the corner, White to play', base=(BC, 1), to_move=O, player=O,
     status='Seki or a ten-thousand-year ko if White plays first.',
     prompt='White to play: spoil the corner.',
     notes='Black can also make seki the other way, but must then add the last move or White kills. '
           'White\'s other first move is a mistake: Black can resolve the ko and White cannot.',
     lines=[Line(S(BC, 3), end='Ten-thousand-year ko.')])
note(title="Bulky seven in the corner: Black's best resistance", base=(BC, 1), pre=S(BC, 3, upto=1), to_move=X, player=X,
     status='Ten-thousand-year ko: the best Black can do.',
     prompt='White played the 2-2 point. Black to play: the best result (Black may play elsewhere).',
     notes='Black answers once, then normally plays elsewhere: White only threatens a ten-thousand-year ko. Playing elsewhere at once lets White kill.',
     lines=[Line(S(BC, 3, first=2), end='Ten-thousand-year ko.')])
note(title="Bulky seven in the corner: Black's other answer", base=(BC, 1), pre=S(BC, 4, upto=2), to_move=O, player=O, status='Seki, if Black adds the necessary move.', prompt='White to play: spoil the corner.', notes='This answer is worse technique for Black: Black must then add a move, or White kills.',
     lines=[Line(S(BC, 4, first=3), end='Seki.')])
note(title="Bulky seven in the corner: Black's necessary move", base=(BC, 1), pre=S(BC, 4, upto=3), to_move=X, player=X, status='Seki, but only if Black plays now.', prompt='Black to play: make seki.', notes='This move is absolutely necessary. If Black plays elsewhere, White kills.',
     lines=[Line(S(BC, 4, first=4), end='Seki.')])
note(title='Bulky seven in the corner: Black omitted the necessary move', base=(BC, 1), pre=S(BC, 5, upto=4), to_move=O, player=O, status='Dead if White plays now.', prompt='Black played elsewhere. White to play and kill.', notes="Black's tenuki was a mistake.",
     lines=[Line(S(BC, 5, first=5), end='Dead.')])
GS = 'Gun Six'
note(title='Gun six, Black to play', base=(GS, 1), to_move=X, player=X,
     status='Alive with 5 points.',
     prompt='Black to play and secure the corner.',
     notes='Either point next to the corner lives with 5 points. The 2-2 point also does, but leaves White a bigger ko threat.',
     lines=[Line(mv('B', 'ba'), end='Alive.'), Line(mv('B', 'ab'), end='Alive.'),
            Line(mv('B', 'bb'), end='Alive, but White keeps a ko threat.')])
note(title='Gun six with an outside liberty', base=(GS, 5), to_move=O, player=X,
     status='Alive with 5 points, even if White plays first.',
     prompt='White attacks. Black to live.',
     notes='The outside liberty lets Black atari; without it that atari would be self-atari.',
     lines=[Line(S(GS, 6), end='Alive.')])
GE = 'Gun Eight'
note(title='Gun eight, White to play', base=(GE, 1), to_move=O, player=O,
     status='Seki, or a ko if Black wants it (no outside liberties).',
     prompt='White to play: spoil the corner.',
     notes='After the 2-2 point Black threatens to atari, forcing White\'s descent. Seki is usual; Black can choose a two-stage ko, '
           'which favours White.',
     lines=[Line(S(GE, 2), S(GE, 3, first=4), checks=[(1, GE, 3)], end='Seki in sente.')])
note(title="Gun eight: Black's 1-3 answer", base=(GE, 1), pre=S(GE, 7, upto=2), to_move=O, player=O, status='Seki.', prompt='White to play: spoil the corner.', notes='A more straightforward way to seki. The next two moves are miai.',
     lines=[Line(S(GE, 7, first=3), end='Seki.')])
note(title="Gun eight: Black's throw-in", base=(GE, 1), pre=S(GE, 5, upto=4), to_move=O, player=O, status='Two-stage ko.', prompt='Black threw in. White to play: get the best result.', notes='Black needs two more big ko threats than White, so this ko favours White.',
     lines=[Line(S(GE, 5, first=5), end='Two-stage ko.')])
note(title='Gun eight with an outside liberty', base=(GE, 9), to_move=O, player=X,
     status='Alive with 7 points.',
     prompt='White attacks. Black to live.',
     notes='The outside liberty lets Black atari at the end.',
     lines=[Line(S(GE, 10), end='Alive.')])
BE = 'Bulky Eight in the Corner'
note(title='Bulky eight in the corner, Black to play', base=(BE, 2), to_move=X, player=X,
     status='Alive if Black takes the vital point.',
     prompt='Black to play and live.',
     notes='',
     lines=[Line(S(BE, 2), end='Alive.')])
note(title='Bulky eight in the corner, White to play', base=(BE, 2), to_move=O, player=O,
     status='Sente seki, or a ten-thousand-year ko.',
     prompt='White to play: spoil the corner.',
     notes='After the 2-2 point Black can play elsewhere. White can later make a ten-thousand-year ko, or leave it for seki.',
     lines=[Line(S(BE, 6), end='Ten-thousand-year ko (or White leaves it as seki).')])
note(title='Bulky eight without a descent', base=(BE, 12), to_move=O, player=O,
     status='Dead if White plays first.',
     prompt='White to play and kill.',
     notes='Missing the descent on the left, Black has a shortage of liberties.',
     lines=[Line(S(BE, 13), end='Dead.')])
note(title='Bulky eight without a descent: Black answers on the left', base=(BE, 12), pre=S(BE, 14, upto=2), to_move=O, player=O,
     status='Dead.', prompt='White played the 2-2 point, and Black answered at the 1-2 point on the left. White to play and kill.',
     notes='Black\'s shortage of liberties still tells.',
     lines=[Line(S(BE, 14, first=3), end='Dead.')])
RE = 'Rectangular Eight in the Corner'
note(title='Rectangular eight in the corner, Black to play', base=(RE, 1), to_move=X, player=X,
     status='Alive: many moves live, the 2-3 point is best.',
     prompt='Black to play and live.',
     notes='The 2-3 point is least affected by White\'s ko threats, and is also White\'s key point.',
     lines=[Line(lt(RE, 1, 'B' + a), end='Alive.' if a == 'a' else 'Alive, but more exposed to ko threats.') for a in 'abcdefg'])
note(title='Rectangular eight in the corner, White to play', base=(RE, 2), to_move=O, player=O,
     status='Hyperactive: White\'s 2-3 point gives seki in sente (no outside liberties).',
     prompt='White to play: spoil the corner.',
     notes='Black\'s 1-2 point avoids a ko; the 1-4 point at the end is necessary. Other Black answers give a ten-thousand-year ko '
           'or an approach ko.',
     lines=[Line(S(RE, 3), end='Seki in sente.')])
note(title='Rectangular eight in the corner: Black answers the 2-3 point', base=(RE, 2), pre=S(RE, 3, upto=1), to_move=X, player=X, status='Seki (White keeps sente), with no ko.', prompt='White played the 2-3 point. Black to play: avoid a ko.', notes='The 1-2 point avoids ko, and the last move on the 1-4 point is necessary. The 2-2 point invites an approach ko; a different fourth move gives a ten-thousand-year ko.',
     lines=[Line(S(RE, 3, first=2), end='Seki.')])
note(title="Rectangular eight in the corner: Black's 1-1 answer", base=(RE, 2), pre=S(RE, 4, upto=4), to_move=O, player=O, status='Ten-thousand-year ko.', prompt='White to play: get the best result.', notes='Despite taking sente, this is generally worse for Black than seki.',
     lines=[Line(S(RE, 4, first=5), end='Ten-thousand-year ko.')])
note(title="Rectangular eight in the corner: Black's 2-2 answer", base=(RE, 2), pre=S(RE, 5, upto=2), to_move=O, player=O, status='Approach ko: Black takes first, White owes an approach move.', prompt='Black answered at the 2-2 point. White to play: get a ko.', notes="Black's 2-2 point invites the ko.",
     lines=[Line(S(RE, 5, first=3), end='Approach ko.')])
note(title='Rectangular eight with an outside liberty', base=(RE, 8), to_move=O, player=X,
     status='Alive with 7 points.',
     prompt='White attacks. Black to live.',
     notes='Against White\'s 2-3 point, any of the three points around it works.',
     lines=[Line(S(RE, 9) + [('X', p)], end='Alive.') for p in sorted(q for q, lab in cells(RE, 9).items() if lab == '.(c)')])
SN = 'Square nine in the corner'
note(title='Square nine in the corner', base=(SN, 1), to_move=O, player=O,
     status='Sente seki if White plays first (no outside liberties).',
     prompt='White to play: make seki.',
     notes='Black\'s last move prevents a ten-thousand-year ko; if Black skips it, White kills with a bulky five.',
     lines=[Line(S(SN, 2), end='Seki.'), Line(S(SN, 4), end='Seki.')])
note(title="Square nine in the corner: Black's answers", base=(SN, 1), pre=S(SN, 2, upto=3), to_move=X, player=X, status='Sente seki for White, with no ko.', prompt='Black to play: make seki.', notes='The 1-2 point avoids a two-stage ko. At the end Black must add a move (either point works), or White starts a ten-thousand-year ko or kills.',
     lines=[Line(S(SN, 2, first=4), end='Seki.'), Line(S(SN, 2, first=4, at={6: 'b'}), end='Seki.')])
note(title='Square nine in the corner: Black tenukis', base=(SN, 1), pre=S(SN, 3, upto=6), to_move=O, player=O, status='Dead: Black is reduced to a bulky five.', prompt='Black played elsewhere. White to play and kill.', notes='Black cannot resist by filling the ko.',
     lines=[Line(S(SN, 3, first=7), end='Dead.')])
note(title="Square nine in the corner: Black's 2-1 answer", base=(SN, 1), pre=S(SN, 5, upto=4), to_move=O, player=O, status='Two-stage ko.', prompt='White to play: get a ko.', notes="Black's fourth move here is not so good: it invites a two-stage ko.",
     lines=[Line(S(SN, 5, first=5), end='Two-stage ko.')])
note(title='Square nine with one outside liberty', base=(SN, 9), to_move=O, player=O,
     status='Seki, but White must add a move in gote.',
     prompt='White to play: make seki.',
     notes='The same main line, then White fills the outside liberty.',
     lines=[Line(S(SN, 9), end='Seki (White ends in gote).')])
note(title='Square nine with two outside liberties', base=(SN, 10), to_move=O, player=X,
     status='Alive: the seki attempt fails.',
     prompt='White attacks. Black to live.',
     notes='White\'s moves are better kept as ko threats.',
     lines=[Line(S(SN, 10), end='Alive.')])
WT = 'Walkie Talkie Seven'
note(title='Walkie-talkie seven', base=(WT, 2), to_move=O, player=O,
     status='Seki or ko if White plays first (two or fewer outside liberties).',
     prompt='White to play: spoil the corner.',
     notes='After the vital point, Black can play elsewhere (White then chooses seki or a throw-in ko) or make a '
           'ten-thousand-year ko. Answering on the edge instead gives a direct ko, which is worse for Black.',
     lines=[Line(S(WT, 2), end='Black tenukis or makes a ten-thousand-year ko.')])
note(title='Walkie-talkie seven: Black answers the vital point', base=(WT, 2), pre=S(WT, 2, upto=1), to_move=X, player=X, status='Seki or ko, but not a direct ko.', prompt='White took the vital point. Black to play: get the best result.', notes="Black's best answer. Answering on the edge instead gives a direct ko.",
     lines=[Line(S(WT, 2, first=2), end='Now Black can tenuki or make a ten-thousand-year ko.')])
note(title="Walkie-talkie seven: Black's edge answer", base=(WT, 2), pre=S(WT, 13, upto=2), to_move=O, player=O, status='Direct ko.', prompt='White to play: get a ko.', notes="Black's answer on the edge is worse than the main line.",
     lines=[Line(S(WT, 13, first=3), end='Direct ko.')])
TG = 'Tripod Group'
note(title='Tripod group', base=(TG, 2), to_move=O, player=X,
     status='Alive, if Black answers each attack correctly.',
     prompt='White attacks. Black to live.',
     notes='Block on the left: answer at the 1-3 point (making a short J group). Push on top: answer at the 2-2 point. '
           '1-3 placement: answer at the 2-2 point, and later the throw-in at the corner is the key.',
     lines=[Line(S(TG, 3), end='Alive (now a short J group).')])
note(title='Tripod group: White pushes on top', base=(TG, 2), pre=S(TG, 11, upto=1), to_move=X, player=X,
     status='Alive.', prompt='White pushed on top. Black to live.', notes='Answer the push at the 2-2 point.',
     lines=[Line(S(TG, 11, first=2), end='Alive.')])
note(title='Tripod group: White pushes on top, then blocks on the left', base=(TG, 2), pre=S(TG, 11) + S(TG, 12, upto=1), to_move=X, player=X,
     status='Alive.', prompt='After the push on top and Black\'s 2-2 point, White blocked on the left. Black to live.',
     notes='This second attack is much easier.', lines=[Line(S(TG, 12, first=2), end='Alive.')])
note(title='Tripod group: White pushes on top, then descends', base=(TG, 2), pre=S(TG, 11) + S(TG, 13, upto=1), to_move=X, player=X,
     status='Alive.', prompt='After the push on top and Black\'s 2-2 point, White descended on the top edge. Black to live.',
     notes='This answer is necessary for unconditional life; if Black plays elsewhere, White can make a ko.',
     lines=[Line(S(TG, 13, first=2), end='Alive.')])
note(title='Tripod group: the 1-3 placement', base=(TG, 2), pre=S(TG, 17, upto=1), to_move=X, player=X,
     status='Alive.', prompt='White placed at the 1-3 point on the left. Black to live.',
     notes='Normally answered at the 2-2 point. Answering on the other side still lives, but only with a double ko.',
     lines=[Line(S(TG, 17, first=2), end='Alive.')])
note(title='Tripod group: the 1-3 placement, then the block', base=(TG, 2), pre=S(TG, 17) + S(TG, 18, upto=1), to_move=X, player=X,
     status='Alive (oshitsubushi).', prompt='After the 1-3 placement and Black\'s 2-2 point, White blocked on the left. Black to live.',
     notes='White aims at a ko or a bent four in the corner. The throw-in at the corner is the key move; then Black lives by oshitsubushi.',
     lines=[Line(S(TG, 18, first=2), S(TG, 19), checks=[(1, TG, 19)], end='Alive (oshitsubushi).')])
note(title='Tripod group: the 1-3 placement, White captures the throw-in', base=(TG, 2), pre=S(TG, 17) + S(TG, 18) + S(TG, 20, upto=1),
     to_move=X, player=X, status='Alive (oshitsubushi).',
     prompt='After the 1-3 placement, the block on the left and Black\'s throw-in at the corner, White captured the throw-in stone. Black to live.',
     notes='Black lives by oshitsubushi here as well.',
     lines=[Line(list(S(TG, 20, first=2)), end='Alive (oshitsubushi).')])  # list: White 1 captured a stone the diagram shows
note(title='Tripod group with a White stone on top', base=(TG, 26), to_move=O, player=O,
     status='Dead if White plays first.',
     prompt='White to play and kill.',
     notes='Surrounding stones matter: with this stone the block and the 2-2 point kill.',
     lines=[Line(S(TG, 26), end='Dead.')])
note(title='Tripod group with a White stone on the left', base=(TG, 27), to_move=O, player=O,
     status='Dead if White plays first.',
     prompt='White to play and kill.',
     notes='The push on top kills; the 1-4 point falsifies the eye on the side.',
     lines=[Line(S(TG, 27), end='Dead.')])
J3 = 'Joseki Related Life And Death Example 3 _ Solution'
note(title='Corner after a 3-3 invasion (joseki example 3)', base=(J3, 1), to_move=X, player=X,
     status='Black to play gets at least a ko; most White defences die.',
     prompt='Black to play: attack the corner.',
     notes='The 2-1 placement. White\'s best resistance leads to a ko.',
     sources=[J3, 'Joseki-related life-and-death example 3'],
     lines=[Line(S(J3, 1), end='Ko.')])
note(title='Corner after a 3-3 invasion (joseki example 3): White answers', base=(J3, 1), pre=S(J3, 1, upto=1), to_move=O, player=O, status='Ko with the best resistance.', prompt='Black placed at the 2-1 point. White to play: get the best result.', notes='Most other answers die.', sources=[J3],
     lines=[Line(S(J3, 1, first=2), end='Ko.')])
for _n, _u in ((2, 4), (3, 4), (4, 4), (5, 2)):
    note(title=f'Corner after a 3-3 invasion (joseki example 3): White dies {_n - 1}', base=(J3, 1), pre=S(J3, _n, upto=_u),
         to_move=X, player=X, status='Dead if Black plays correctly.', prompt='Black to play and kill.',
         notes='White\'s resistance here is inferior to the line that gives a ko.', sources=[J3],
         lines=[Line(S(J3, _n, first=_u + 1), end='Dead.')])
J5 = 'Joseki-related life-and-death example 5'
note(title='3-3 invasion under a 4-4 stone: White to live', base=(J5, 2), to_move=O, player=O,
     status='Alive if White plays the diagonal move under the block.',
     prompt='White to play and live.',
     notes='After the 3-3 invasion and Black\'s block, the diagonal move lives unconditionally. Turning at the 4-3 point is bad shape.',
     lines=[Line(S(J5, 3), end='Alive: the remaining points are miai.')])
note(title='3-3 invasion under a 4-4 stone: Black hanes on the second line', base=(J5, 2), pre=S(J5, 4, upto=4), to_move=O, player=O,
     status='Alive.', prompt='After the diagonal move, Black\'s block and White\'s 2-2 point, Black played the 5-2 point. White to live.',
     notes='Again White lives.', lines=[Line(S(J5, 4, first=5), end='Alive.')])
note(title='3-3 invasion under a 4-4 stone: Black plays the 6-2 point', base=(J5, 2), pre=S(J5, 10, first=3), to_move=O, player=O,
     status='Alive.', prompt='Black answered the diagonal move at the 6-2 point. White to live.',
     notes='One correct sequence for White, against Black\'s most persistent resistance.',
     lines=[Line(S(J5, 11), checks=[(0, J5, 11)], end='Alive.')])
note(title='3-3 invasion: White\'s bad shape', base=(J5, 5), pre=S(J5, 5), to_move=X, player=X,
     status='Black kills, or at best White gets a ko.',
     prompt='Black to play and kill.',
     notes='Black\'s hane at the head of two stones is too good. Locally White cannot make two eyes; only the clamp aji remains.',
     lines=[Line(S(J5, 6, first=4), end='Dead (clamp aji remains).')])
note(title='3-3 invasion: White\'s bad shape, White answers the hane', base=(J5, 5), pre=S(J5, 5) + S(J5, 6, first=4, upto=4),
     to_move=O, player=O, status='Ko at best.', prompt='Black played the hane at the head of two stones. White to play: get the best result.',
     notes='The other answers die.', lines=[Line(S(J5, 8), checks=[(0, J5, 8)], end='Ko.')])
for _n, _e in ((7, 'Dead: a basic dead shape.'), (8, 'Ko.')):
    note(title=f'3-3 invasion: White\'s bad shape, variation {_n - 6}', base=(J5, 5), pre=S(J5, 5) + S(J5, 6, first=4, upto=4) + S(J5, _n, upto=1),
         to_move=X, player=X, status=_e, prompt='Black to play: get the best result.',
         notes='One of White\'s answers to the hane at the head of two stones.', lines=[Line(S(J5, _n, first=2), end=_e)])
J9 = 'Joseki-related life-and-death example 9'
note(title='J group from a joseki (example 9)', base=(J9, 1), to_move=O, player=O,
     status='Ko if White plays first.',
     prompt='White to play: get the best result.',
     notes='Keep the J group in mind. Black\'s diagonal answer instead dies to the standard killing sequence.',
     lines=[Line(S(J9, 3), end='Ko.')])
note(title='J group from a joseki (example 9): Black answers the hane', base=(J9, 1), pre=S(J9, 3, upto=1), to_move=X, player=X,
     status='Ko: the block is Black\'s best answer.',
     prompt='White played the hane. Black to play: get the best result.',
     notes='The block on the 3-2 point leads to ko. The diagonal move dies to the standard killing sequence.',
     sources=[J9], lines=[Line(S(J9, 3, first=2), end='Ko.')])
for _n, _w in ((4, 'the 3-2 point'), (5, 'the 1-3 point')):
    note(title=f'J group from a joseki (example 9): Black\'s diagonal, then {_w}', base=(J9, 1), pre=S(J9, _n, upto=6),
         to_move=O, player=O, status='Dead if White plays correctly.',
         prompt='Black answered the hane diagonally. White to play and kill.',
         notes='The diagonal answer is Black\'s mistake. White kills with the standard sequence, finishing with a throw-in.'
               + (' White 7 at 8 or 9 also kills.' if _n == 5 else ''),
         sources=[J9], lines=[Line(S(J9, _n, first=7), end='Dead.')])
CA = 'The comb formation is alive'
note(title='Comb formation on the side', base=(CA, 1), to_move=O, player=X,
     status='Alive: the two central points are miai.',
     prompt='White attacks. Black to live.',
     notes='Answer White\'s placement on the second line underneath it, and the first-line placement above it; then the two remaining '
           'points are miai. White\'s first-line blocks at either end are sente, so keep them as ko threats.',
     sources=[CA, 'Comb Formation'],
     lines=[Line(S(CA, 2), end='Alive.')])
for _k, _t, _p in ((2, 'second-line placement, White pushes from the other side',
                    'White placed on the second line, Black answered on the first line, and White played on the right of the placement.'),
                   (3, 'first-line placement, White pushes from the other side',
                    'White placed on the first line, Black answered on the second line, and White played on the right of the placement.')):
    note(title=f'Comb formation on the side: {_t}', base=(CA, 1), pre=S(CA, _k, at={3: 'B4'}, upto=3), to_move=X, player=X,
         status='Alive.', prompt=_p + ' Black to live.', notes='The two points either side of the placement are miai.',
         sources=[CA, 'Comb Formation'], lines=[Line(list(S(CA, _k, at={4: 'W3'}, first=4)), end='Alive.')])
note(title='Comb formation on the side: first-line placement', base=(CA, 1), pre=S(CA, 3, upto=1), to_move=X, player=X,
     status='Alive.', prompt='White placed on the first line. Black to live.',
     notes='Answer the first-line placement on the second line; then the two points either side are miai.',
     sources=[CA, 'Comb Formation'], lines=[Line(S(CA, 3, first=2), end='Alive.')])
note(title='Comb formation on the side: White threatens a snapback', base=(CA, 1), pre=S(CA, 4, upto=3), to_move=X, player=X,
     status='Alive.', prompt='After the first-line placement and Black\'s answer, White played on the first line at the left. Black to live.',
     notes='White threatens a snapback, but Black\'s answer does the trick.',
     sources=[CA, 'Comb Formation'], lines=[Line(S(CA, 4, first=4), end='Alive.')])

CW = "Carpenter's Square - Wrong Attack"
note(title='Carpenter\'s square: the 2-1 trick', base=(CW, 1), pre=S(CW, 1), to_move=X, player=X,
     status='Alive: the descent at the 1-4 point guarantees life (seki at worst).',
     prompt='White played the 2-1 point. Black to live.',
     notes='The 2-1 point is a wrong attack, but the defence is hard to find. After the descent, White\'s 2-2 point gives seki, '
           'and White\'s 3-2 point is met by the 2-1 placement tesuji. In the main line Black must play the vital points '
           'and finally captures two White stones by connect-and-die. Descending on the other side fails.',
     sources=[CW, "Carpenter's Square"],
     lines=[Line(S(CW, 2), S(CW, 4, first=2), S(CW, 6, first=4), S(CW, 7, first=6), S(CW, 8), end='Alive: two White stones die by connect-and-die.')])
note(title='Carpenter\'s square: the 2-1 trick, White\'s 2-2 point', base=(CW, 1), pre=S(CW, 1) + S(CW, 2) + S(CW, 3, first=2, upto=2),
     to_move=X, player=X, status='Seki (as good as alive).', prompt='Black to live.', notes='The easy variation.',
     sources=[CW, "Carpenter's Square"], lines=[Line(S(CW, 3, first=3), end='Seki.')])
note(title='Carpenter\'s square: the 2-1 trick, White connects', base=(CW, 1),
     pre=S(CW, 1) + S(CW, 2) + S(CW, 4, first=2, upto=3) + S(CW, 5, first=4, upto=4),
     to_move=X, player=X, status='Seki (as good as alive).', prompt='White connected. Black to live.', notes='The second easy variation.',
     sources=[CW, "Carpenter's Square"], lines=[Line(S(CW, 5, first=5), end='Seki.')])
WC = "Weak Carpenter's Square"
note(title='Weak carpenter\'s square (corner vacant), White to play', base=(WC, 2), to_move=O, player=O,
     status='Dead if White plays first.',
     prompt='White to play and kill.',
     notes='After the 2-2 point White reduces Black to a squared four, a bulky five or a rectangular six in the corner.',
     lines=[Line(S(WC, 2), end='Dead: the remaining points are miai.')])
note(title='Weak carpenter\'s square (corner vacant): Black blocks on the right', base=(WC, 2), pre=S(WC, 3, upto=2), to_move=O, player=O,
     status='Dead.', prompt='White played the 2-2 point, and Black blocked on its right. White to play and kill.',
     notes='White reduces Black to a rectangular six in the corner.',
     lines=[Line(S(WC, 3, first=3), end='Dead: rectangular six in the corner.')])
note(title='Weak carpenter\'s square (White at the corner), White to play', base=(WC, 4), to_move=O, player=O,
     status='Dead if White plays first.',
     prompt='White to play and kill.',
     notes='With White on the corner of the shape there are many ways to kill after the 2-2 point. Black cannot take the last point '
           'because it is self-atari.',
     lines=[Line(S(WC, 4), end='Dead.')])
note(title='Weak carpenter\'s square (White at the corner): Black plays on the left edge', base=(WC, 4), pre=S(WC, 5, upto=4), to_move=O, player=O,
     status='Dead.', prompt='Black played the 1-4 point on the left edge. White to play and kill.',
     notes='After White\'s next move, the remaining points are miai.',
     lines=[Line(S(WC, 5, first=5), end='Dead: the remaining points are miai.')])
TL = 'Tripod Group with Extra Leg'
note(title='Tripod group with an extra leg (ko)', base=(TL, 1), to_move=O, player=O,
     status='Ko if White plays first (throw-in ko).',
     prompt='White to play: get a ko.',
     notes='The extra exchange on top costs Black a liberty, so oshitsubushi no longer works. The 2-1 point and the descent are the tesuji; '
           'Black takes the ko first, which is best for both. Black\'s throw-in at the corner instead lets White take first.',
     lines=[Line(S(TL, 2), end='Throw-in ko, Black takes first.')])
note(title="Tripod group with an extra leg: Black's answer", base=(TL, 1), pre=S(TL, 2, upto=3), to_move=X, player=X, status='Throw-in ko, Black takes first.', prompt='Black to play: get the best result.', notes='The descent is best for both sides. The throw-in at the corner is inferior: White then takes the ko first.',
     lines=[Line(S(TL, 2, first=4), end='Throw-in ko, Black takes first.')])
note(title="Tripod group with an extra leg: Black's throw-in", base=(TL, 1), pre=S(TL, 3, upto=4), to_move=O, player=O, status='Ko, White takes first.', prompt='Black threw in at the corner. White to play: get a ko.', notes="Black's throw-in is inferior: White takes the ko first.",
     lines=[Line(S(TL, 3, first=5), end='Ko, White takes first.')])
note(title='Tripod group with an extra leg (variant)', base=(TL, 13), to_move=O, player=X,
     status='Alive.',
     prompt='White attacks. Black to live.',
     notes='With the stones on the left side arranged this way, the group is unconditionally alive; White only gains a little '
           'in the endgame by capturing two and giving back one.',
     lines=[Line(S(TL, 14), end='Alive.')])


# ============================ Japanese names ============================
# Only names given on the Sensei's Library pages (kanji and romanization from
# the page; kana from that romanization). Audio: ElevenLabs TTS of the kana
# (Vocab/tts.py), stored as media/go_ja_<key>.mp3.
JAPANESE = {
    'kagigata': ('カギ型', 'かぎがた', 'kagi gata'),
    'sumi_no_hachimokukei': ('隅の八目形', 'すみのはちもくけい', 'sumi no hachimokukei'),
    'sumi_no_itaroku': ('隅の板六', 'すみのいたろく', 'sumi no itaroku'),
    'sumi_no_magari_yonmoku': ('隅の曲り四目', 'すみのまがりよんもく', 'sumi no magari yon moku'),
    'ichigou_masu': ('一合マス', 'いちごうます', 'ichigou masu'),
    'kushigata': ('クシ型', 'くしがた', 'kushi gata'),
    'mannenkou': ('万年コウ', 'まんねんこう', 'mannen-kō'),
}


def japanese_for(title):
    t = title.lower()
    if t == 'l group': return 'kagigata'
    if t.startswith('long l group'): return 'sumi_no_hachimokukei'
    if t.startswith('rectangular six,'): return 'sumi_no_itaroku'
    if t.startswith('bent four in the corner'): return 'sumi_no_magari_yonmoku'
    if t.startswith("carpenter's square"): return 'ichigou_masu'
    if t == 'comb formation on the side': return 'kushigata'
    if t == 'ten-thousand-year ko': return 'mannenkou'
    return None


for _nt in NOTES:
    _k = japanese_for(_nt['title'])
    if _k:
        kanji, kana, romaji = JAPANESE[_k]
        _nt['japanese'] = f'<ruby>{kanji}<rt>{kana}</rt></ruby> ({romaji}) [sound:go_ja_{_k}.mp3]'
