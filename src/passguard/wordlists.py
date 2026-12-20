"""Bundled small word lists (kept short on purpose; not exhaustive)."""

COMMON_PASSWORDS = frozenset("""
password password1 password123 123456 1234567 12345678 123456789 1234567890 qwerty qwerty123
qwertyuiop abc123 111111 000000 123123 letmein welcome admin administrator login iloveyou
monkey dragon master sunshine princess football baseball shadow superman michael trustno1
passw0rd p@ssw0rd changeme secret hello freedom whatever starwars batman charlie donald
football1 zaq12wsx asdfgh asdfghjkl zxcvbnm hunter2 root toor test guest default
""".split())

COMMON_WORDS = frozenset("""
password admin welcome login letmein monkey dragon master sunshine princess football baseball
shadow superman michael secret hello freedom qwerty iloveyou summer winter spring autumn
love angel hockey soccer batman tiger purple orange banana cookie flower ginger
""".split())

KEYBOARD_ROWS = ["qwertyuiop", "asdfghjkl", "zxcvbnm", "1234567890"]

PASSPHRASE_WORDS = tuple("""
able acid aged also area army atom aunt away back bake ball band bank barn base bath bead beam
bean bear beat bell belt bike bird blue boat bold bone book boot born bowl brave bread brick
bride brook bulb burn cabin cake calm camp candy cape card cargo cart cave chair chalk charm
chef chess chief churn cider city clay clean clerk cliff clock cloud clover coast coin cold
comet coral corn couch crane crisp crown cube curve daisy dance dawn deer delta desk dock dome
door dove draft dream drum dune eagle earth easel echo elbow elm ember fable falcon farm feast
fern field fig finch fire flame flint flute foam fog forest fox frost gate gem glade glass
globe goat grain grape grass grove gull hammer harbor hawk hazel heart hedge hill honey hood
horn house ice igloo inch iris iron island ivory jade jar jazz jelly jewel jolly kayak kettle
kite knot lake lamp lane lark leaf lemon lilac lime linen lion lotus lunar maple marsh meadow
melon mint mist moon moss moth mouse nest night north nova oak oasis ocean olive onyx opal
orbit otter owl paddle panda paper peach pearl pebble pine plum polar pond poppy quail quartz
quill rain raven reed ridge river robin rock rose sage sail sand seal shell silk silver sky
snow spark spruce star stone storm swan tea thorn tide tiger torch tulip vale velvet violet
wave wheat willow wind wolf wren yarn yew zebra zest
""".split())