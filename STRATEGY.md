# Strategy

## What this poem is trying to do

This entry is a quiet free-verse poem about a single, very modern kind of
grief: a message that is fully written, meant completely, and never sent.
It does not tell the story of a relationship, an argument, or a goodbye.
It stays inside one small moment — late at night, in a dark kitchen, with
a phone in someone's hands — and lets that moment carry everything the
speaker cannot say out loud.

The opening fixes the scene in one stroke: "You write it at 2:47, in a
kitchen gone dark, / phone light on your face, the house holding its
breath." The precise time, the dark room, and the house itself holding
its breath make the unsent message feel like something the whole world
is waiting on, even though nothing is actually happening. That tension —
between how large the feeling is and how still the scene is — is the
engine of the whole poem.

## 1. The feeling of the unsent message

This is the poem's first priority, and every choice serves it. The
message is never quoted in full. We only ever see its beginning — "I
still — you begin, then stop." — because the poem understands that the
feeling lives in the not-finishing. The cursor that "can wait longer
than you can" turns a blinking piece of interface into the other party
in the scene: patient, indifferent, and impossible to outlast.

The drafts folder holds "eleven versions of goodbye, / none of them
brave enough to be the last one," which captures the loop the feeling
actually follows in real life. Some nights the speaker only changes a
comma. Some nights they write it all again, shaking, "thumb above the
blue arrow, close enough to feel it — / and set the phone face-down,
like covering a mouth." The message stays unsent not out of indifference
but out of a clear-eyed fear the poem states plainly: "if you send it,
it ends in daylight — / answered, or not answered, either way an
ending." Keeping it unsent keeps the other person "still, somehow,
reachable: / not gone, just one unsent sentence away." That is the
emotional truth the poem is built around — the unsent message is not a
failure to communicate; it is the last place the relationship still
exists.

## 2. Craft: imagery, rhythm, and language

The imagery is drawn almost entirely from the phone itself, re-seen
through feeling: the blinking cursor, words deleted "backwards into
silence," the blue arrow of the send button, a phone set face-down
"like covering a mouth," a screen that dims at the end. Nothing is
imported from outside the scene, so the images feel found rather than
decorated.

The rhythm follows the act of typing and deleting. Short, broken
movements — a beginning that stops, a comma changed, a thumb hovering —
alternate with longer, rolling lines when the speaker rehearses the
reasons for waiting until tomorrow. The language is deliberately plain
and contemporary, with no archaisms and no forced rhyme; the second
person ("You write it," "You tell yourself tomorrow") puts the reader
inside the hands holding the phone rather than watching a character
from outside.

Above all, the poem practises restraint. It never names who "they" are,
never explains what happened between them, and never raises its voice.
The ending stays quiet on purpose: "The screen dims. You leave the
thread open." No send, no reply, no resolution — just a thread left
open, which is both literally what happens on the phone and exactly
where the feeling is left.

## 3. Originality

Poems about unsent letters are an old tradition; this one relocates
that tradition into the specific mechanics of a phone — drafts, a
blinking cursor, a send arrow hovered over and withdrawn, a thread left
open overnight. Details like the eleven drafts and the night spent
changing only a comma are specific enough to be recognisable to anyone
who has lived this moment, without ever becoming a list of tech
references. The conceit that unsending is a way of keeping someone
reachable, rather than simply cowardice, gives the familiar situation a
fresh angle.

## 4. Theme fit

The theme is the last message you never sent, and the poem never leaves
it. Every line is either the writing, the deleting, the hovering, or
the reasoning that keeps the message unsent. There is no subplot, no
flashback, and no sent message smuggled in for closure — the poem earns
its fit by staying with the single unsent sentence from the first line
to the dimming screen.

## The program

The delivery matches the poem's restraint. `main.py` is small and
deterministic: it holds the poem as a single constant, creates the
output directory if needed, and writes only that poem, unchanged, to
`/output/entry.txt`. It takes no input, uses no network, and has no
randomness or external dependencies beyond the Python standard library,
so every run produces exactly the same entry.
