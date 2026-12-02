"""Harder exam MCQs modelled on the Gemini/NotebookLM quiz Gary shared (Dec 2026).
Patterns copied:
  twocase      – two cases side by side (Neuron X vs Neuron Y); options swap or blur the pair
  manipulate   – a drug/toxin/lesion changes ONE step of a mechanism; predict the knock-on effect
  lesion       – what is preserved vs impaired after damage to one structure
  groups       – two experimental groups; predict the difference and why
  theory       – 'according to X's perspective, why…'
  multi        – select ALL that apply (ans = list of correct indexes)
Every option carries its own explanation (oexp), shown after the paper is submitted.
Run: python3 tools/gemini_style.py   (idempotent: replaces all xg-* questions)"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
Q = []
def q(deck, typ, text, opts, ans, why):
    """opts = [(text, explanation), ...]; ans = int or list of ints"""
    m = dict(deck=deck, type=typ, q=text, opts=[o for o, _ in opts], oexp=[e for _, e in opts], why=why)
    if isinstance(ans, list): m["ans"] = ans; m["a"] = ans[0]; m["q"] += "\n(Select ALL that apply.)"
    else: m["a"] = ans
    Q.append(m)

# ---------- Nerve Cells ----------
D = "Nerve Cells"
q(D, "twocase", "Neuron P has a thick myelin sheath; Neuron Q is unmyelinated but otherwise identical. Both receive the same stimulus, strong enough to pass threshold. What should happen?",
  [("Both fire same-sized action potentials, but P's reaches the axon terminal sooner", "All-or-none: size is the same; myelin only changes speed (saltatory conduction)."),
   ("P fires a larger action potential than Q, because myelin amplifies the signal", "Myelin insulates and speeds conduction; it never changes the size of an action potential."),
   ("Q conducts faster, because its signal does not have to jump between nodes", "Reversed: jumping from node to node is exactly what makes myelinated axons faster."),
   ("Only P fires, because an unmyelinated axon cannot reach threshold", "Unmyelinated axons still fire; they just conduct more slowly.")], 0,
  "Myelin changes conduction speed, not action-potential size. That separates the all-or-none law from saltatory conduction.")
q(D, "manipulate", "A toxin stops the sodium-potassium pump but leaves the voltage-gated channels working. Over the next hours, what happens to the neuron?",
  [("The gradients run down, so it can't restore its resting potential and firing fades", "The pump (3 Na⁺ out, 2 K⁺ in) is what restores and maintains the gradient after firing."),
   ("It instantly loses the ability to fire even a single action potential", "Firing uses the existing gradient and gated channels, so a few action potentials are still possible at first."),
   ("Its action potentials become larger, because sodium can't be pumped back out", "All-or-none: the size doesn't grow; the gradient only weakens over time."),
   ("Nothing changes, because the pump plays no part once the neuron is at rest", "The pump is needed to keep the resting potential at about −70 mV.")], 0,
  "Channels make the action potential; the pump restores the resting state. Knock out the pump and the neuron fails slowly, not instantly.")
q(D, "multi", "Which statements about refractory periods are correct?",
  [("In the absolute refractory period, no stimulus can trigger another action potential", "Correct: firing is impossible regardless of stimulation."),
   ("In the relative refractory period, a stronger-than-usual stimulus can trigger firing", "Correct: firing is possible but needs extra stimulation."),
   ("Refractory periods make each following action potential larger", "Wrong: action potentials stay the same size (all-or-none)."),
   ("In the relative refractory period the neuron fires on its own without a stimulus", "Wrong: it still needs a stimulus, and a stronger one than usual.")], [0, 1],
  "Absolute = impossible; relative = possible only with a stronger stimulus.")
q(D, "multi", "Which are jobs done by glial cells?",
  [("Building myelin sheaths (oligodendrocytes in the CNS, Schwann cells in the PNS)", "Correct."),
   ("Guiding neurons to their place during early development (radial glia)", "Correct: radial glia guide migration and growth."),
   ("Removing waste when neurons die", "Correct: glia clean up after neuron death."),
   ("Firing action potentials to carry messages to muscles", "Wrong: that's the job of motor neurons, not glia.")], [0, 1, 2],
  "Glia support, insulate, guide and clean up; neurons carry the signals.")

# ---------- Synapses ----------
D = "Synapses"
q(D, "twocase", "Synapse A's receptor opens an ion channel directly when the transmitter binds. Synapse B's receptor activates a G-protein. Which comparison is correct?",
  [("A: fast and brief; B: slower and longer-lasting via second messengers", "Ionotropic = direct channel, fast; metabotropic = G-protein and second messenger, slow and long-lasting."),
   ("A: slow, long-lasting effects; B: fast effects under 1 ms", "The pair is swapped."),
   ("Both give identical fast effects; only the neurotransmitter differs", "Receptor type changes the speed and duration of the effect."),
   ("A works through cyclic AMP; B opens a ligand-gated channel directly", "Swapped mechanisms: cyclic AMP is the metabotropic second messenger.")], 0,
  "Ionotropic vs metabotropic: same transmitter, different receptor, different timing.")
q(D, "manipulate", "A drug stops calcium from entering the presynaptic terminal. What happens when an action potential arrives there?",
  [("Little or no transmitter is released, so the next cell barely responds", "Calcium entry is the trigger for exocytosis."),
   ("Transmitter is released normally but can't be taken back by reuptake", "That would be a reuptake blocker (like an SSRI), not a calcium blocker."),
   ("Release is normal, but the postsynaptic receptors are blocked", "That describes an antagonist at the receptor."),
   ("The action potential can't travel down the axon to the terminal", "Calcium entry happens at the terminal; conduction along the axon uses sodium and potassium.")], 0,
  "Action potential → calcium in → exocytosis. Remove the calcium step and the chain stops at release.")
q(D, "manipulate", "A drug keeps chloride channels on the postsynaptic membrane open longer after GABA binds. What is the effect?",
  [("Stronger, longer IPSPs, so the neuron is less likely to fire", "Chloride entering hyperpolarises the cell: an IPSP, the active brake."),
   ("Stronger, longer EPSPs, so the neuron is more likely to fire", "Chloride entry makes the inside more negative, which is inhibitory, not excitatory."),
   ("More GABA is released from the presynaptic terminal into the cleft", "The drug acts on postsynaptic channels, not on release."),
   ("GABA is broken down faster by enzymes in the synaptic cleft", "Nothing here changes enzymatic degradation.")], 0,
  "IPSP = potassium out or chloride in → hyperpolarisation → firing less likely.")
q(D, "multi", "Which of these END the action of a neurotransmitter in the synapse?",
  [("Reuptake into the presynaptic terminal", "Correct: transporters take the transmitter back."),
   ("Breakdown by enzymes such as monoamine oxidase", "Correct: enzymatic degradation."),
   ("Exocytosis of more synaptic vesicles", "Wrong: exocytosis RELEASES transmitter."),
   ("Binding to postsynaptic receptor sites", "Wrong: binding is how the transmitter acts, not how it is cleared.")], [0, 1],
  "Release (exocytosis) → binding → clearance (reuptake or enzymatic degradation).")
q(D, "multi", "Which statements describe how a postsynaptic neuron decides whether to fire?",
  [("It adds up EPSPs and IPSPs arriving over time and from different places", "Correct: temporal and spatial summation."),
   ("It fires if the summed input reaches the threshold of excitement", "Correct."),
   ("One IPSP is enough to trigger an action potential", "Wrong: IPSPs make firing less likely."),
   ("EPSPs hyperpolarise the membrane", "Wrong: EPSPs depolarise; IPSPs hyperpolarise.")], [0, 1],
  "Firing depends on the balance of excitation and inhibition summed to threshold.")

# ---------- Nervous System ----------
D = "Nervous System"
q(D, "lesion", "A stroke damages only a patient's occipital lobe. Which abilities are impaired and which are preserved?",
  [("Vision impaired; hearing, touch and speech preserved", "The occipital lobe is the visual centre; other lobes are untouched."),
   ("Hearing impaired; vision and touch preserved", "Hearing is temporal lobe."),
   ("Speech production impaired; vision and hearing preserved", "Fluent speech is Broca's area in the frontal lobe."),
   ("Balance and coordination impaired; vision preserved", "Balance is the cerebellum.")], 0,
  "Map the damaged structure to its function, and everything else is preserved.")
q(D, "twocase", "Patient A speaks fluently but makes no sense and struggles to understand others. Patient B understands everything but speaks slowly and with great effort. Where are their lesions?",
  [("A: Wernicke's area (left temporal); B: Broca's area (left frontal)", "Wernicke's = meaning and comprehension; Broca's = production."),
   ("A: Broca's area (left frontal); B: Wernicke's area (left temporal)", "Swapped."),
   ("Both: Broca's area, with different severity", "Their problems are qualitatively different (comprehension vs production)."),
   ("A: cerebellum; B: medulla", "Neither structure is a language area.")], 0,
  "Comprehension vs production splits Wernicke's from Broca's.")
q(D, "groups", "Study 1 must show WHICH brain area becomes active during a task, with good spatial detail and no injection. Study 2 must show WHEN the brain responds, to the millisecond. Which pairing of methods fits?",
  [("Study 1: fMRI; Study 2: EEG", "fMRI has good spatial detail without injection; EEG has excellent timing."),
   ("Study 1: EEG; Study 2: fMRI", "Swapped: EEG has poor spatial resolution."),
   ("Study 1: PET; Study 2: CT", "PET needs a radioactive injection, and CT shows structure, not timing."),
   ("Study 1: CT; Study 2: MRI", "Both are structural scans, so neither shows activity.")], 0,
  "Choose the method by what the question needs: location (spatial) or timing (temporal).")
q(D, "multi", "Which are functions of the hypothalamus?",
  [("Regulating body temperature", "Correct."),
   ("Controlling eating and drinking", "Correct."),
   ("Signalling the pituitary gland to change hormone release", "Correct."),
   ("Relaying visual information to the cortex", "Wrong: that's the thalamus, the sensory relay station.")], [0, 1, 2],
  "Hypothalamus = temperature, eating, drinking, sleep-wake, sexual behaviour, emotion, pituitary control.")
q(D, "multi", "Which methods show brain ACTIVITY rather than only brain structure?",
  [("EEG", "Correct: it records electrical activity."),
   ("PET", "Correct: it shows which cells use radioactive glucose."),
   ("fMRI", "Correct: it tracks oxygenation in active areas."),
   ("CT", "Wrong: CT uses X-rays to show structure.")], [0, 1, 2],
  "Structure: CT, MRI. Activity: EEG, PET, fMRI.")

# ---------- Sensation & Perception ----------
D = "Sensation & Perception"
q(D, "twocase", "You stop feeling your watch on your wrist because the touch receptors stop responding. Separately, you stop noticing the classroom aircon although your ear's receptors are still responding. Which pairing is correct?",
  [("Watch: sensory adaptation; aircon: habituation", "Adaptation happens at the receptors; habituation happens in the brain's attention."),
   ("Watch: habituation; aircon: sensory adaptation", "Swapped."),
   ("Both are sensory adaptation", "For the aircon the receptors still respond, so it isn't adaptation."),
   ("Both are habituation", "For the watch the receptors themselves stopped responding.")], 0,
  "Ask where the 'switching off' happens: receptors (adaptation) or brain attention (habituation).")
q(D, "twocase", "Light A and Light B have the same main wavelength. A has a much larger amplitude; B is mixed with many other wavelengths. What will a viewer notice?",
  [("A looks brighter; B looks less saturated (less pure)", "Amplitude → brightness; mixing wavelengths → lower saturation."),
   ("A looks a different hue; B looks brighter", "Same wavelength means the same hue."),
   ("A looks less saturated; B looks brighter", "Swapped properties."),
   ("No difference, because the wavelength is the same", "Amplitude and purity also change what we see.")], 0,
  "Hue = wavelength; brightness = amplitude; saturation = purity.")
q(D, "multi", "Which are MONOCULAR depth cues (they work with one eye)?",
  [("Linear perspective", "Correct."),
   ("Texture gradient", "Correct."),
   ("Overlap (interposition)", "Correct."),
   ("Binocular disparity", "Wrong: it needs both eyes.")], [0, 1, 2],
  "Binocular cues: disparity and convergence. Most pictorial cues are monocular.")
q(D, "multi", "Which statements about the two theories of colour vision are correct?",
  [("Trichromatic theory explains colour through three types of cones", "Correct (Young–Helmholtz)."),
   ("Opponent-process theory explains colour afterimages", "Correct (Hering)."),
   ("Trichromatic theory explains why staring at red leaves a green afterimage", "Wrong: afterimages are opponent-process."),
   ("Opponent-process theory says there are exactly three cone types", "Wrong: that's the trichromatic claim.")], [0, 1],
  "Trichromatic works at the cones; opponent-process at later neurons.")
q(D, "groups", "Group 1 is told an ambiguous drawing shows a rat; Group 2 is told it shows a man's face. Both then look at the same drawing. What will they report, and why?",
  [("Different things, because expectations shape perception (top-down)", "Expectation is top-down processing."),
   ("The same thing, because bottom-up input from the drawing is identical", "Identical input doesn't guarantee identical perception."),
   ("Nothing, because the drawing is below the absolute threshold", "The drawing is clearly visible."),
   ("Different things, because their retinas transduce the image differently", "Transduction is the same; the difference is interpretation.")], 0,
  "Same sensation, different perception: that's top-down processing and perceptual set.")

# ---------- Memory ----------
D = "Memory"
q(D, "lesion", "A patient has both hippocampi removed; the cerebellum, motor cortex and prefrontal cortex are intact. Which outcome is expected?",
  [("No new declarative memories; new motor skills and STM still work", "Hippocampus = new declarative memories; skills (cerebellum) and STM (prefrontal) are spared, as with H.M."),
   ("Loses memories from before surgery; forms new ones normally", "That's retrograde amnesia, the opposite pattern."),
   ("Can't learn new motor skills; forms new facts and events normally", "Skills depend on the cerebellum, which is intact."),
   ("Loses short-term memory; new long-term memories form normally", "STM is linked to the prefrontal cortex, which is intact.")], 0,
  "Match each memory system to its brain area, then ask which areas were damaged.")
q(D, "twocase", "Student A learned Spanish first, then French; in a Spanish test she keeps writing French words. Student B learned the old syllabus definitions and keeps writing them in a test on the new syllabus. Which pairing is correct?",
  [("A: retroactive interference; B: proactive interference", "A: new (French) disrupts old (Spanish). B: old disrupts new."),
   ("A: proactive interference; B: retroactive interference", "Swapped."),
   ("Both are retroactive interference", "For B, the old material is doing the interfering."),
   ("Both are proactive interference", "For A, the newer material is doing the interfering.")], 0,
  "Ask which came first and which one is being disrupted.")
q(D, "multi", "Which statements correctly compare Broadbent's and Treisman's models of attention?",
  [("Broadbent: an all-or-none filter blocks unattended messages", "Correct."),
   ("Treisman: unattended messages are weakened, not fully blocked", "Correct: attenuation."),
   ("Broadbent: unattended messages are analysed for meaning before the filter", "Wrong: in Broadbent's model the filter acts early, before meaning."),
   ("Treisman: unattended messages go straight into long-term memory", "Wrong: they are weakened; they don't bypass processing.")], [0, 1],
  "Filter (blocked) vs attenuation (weakened) is the whole difference, and it explains hearing your name at a party.")
q(D, "groups", "Group 1 learns a word list by repeating it aloud. Group 2 thinks about how each word relates to their own life. Tested a week later, what is expected?",
  [("Group 2 recalls more: meaning-based processing adds retrieval cues", "Elaborative rehearsal and the levels-of-processing model."),
   ("Group 1 recalls more, because repetition is the strongest way to encode", "Rote (maintenance) rehearsal is shallow."),
   ("No difference, because both groups rehearsed for the same time", "Depth of processing matters, not just time."),
   ("Group 2 recalls less, because thinking about meaning overloads STM", "Meaningful links help LTM rather than overloading STM.")], 0,
  "Depth beats repetition for long-term memory.")
q(D, "multi", "In the exam, a student can't recall a definition she studied. Which could explain this?",
  [("Encoding failure: it was never properly encoded in the first place", "Correct."),
   ("Retrieval cues in the exam don't match those present when she learned it", "Correct: encoding specificity."),
   ("Interference from similar material she learned later", "Correct: retroactive interference."),
   ("Sensory adaptation to the exam paper", "Wrong: adaptation is about receptors, not memory retrieval.")], [0, 1, 2],
  "Forgetting can happen at encoding, storage or retrieval.")

# ---------- Learning 1 ----------
D = "Learning 1"
q(D, "theory", "According to Rescorla's cognitive perspective on classical conditioning, why does a neutral stimulus become a conditioned stimulus?",
  [("Because it reliably predicts the UCS, so the animal comes to expect it", "Conditioning works because the CS gives information (an expectancy) that the UCS is coming."),
   ("Simply because the two occur close together, whether or not one predicts the other", "Rescorla showed pairing alone isn't enough; prediction is what matters."),
   ("Because the animal is reinforced after it responds", "That describes operant conditioning."),
   ("Because the UCS comes just before the neutral stimulus", "Backward pairing makes conditioning weak or absent.")], 0,
  "The cognitive view: the CS is a signal the animal learns to expect the UCS from.")
q(D, "twocase", "Rat A presses a lever to receive food. Rat B presses a lever to switch off a loud noise. Which pairing is correct?",
  [("A: positive reinforcement; B: negative reinforcement", "Both increase lever-pressing: A by adding something pleasant, B by removing something unpleasant."),
   ("A: positive reinforcement; B: negative punishment", "Punishment decreases behaviour, but B's pressing increases."),
   ("A: negative reinforcement; B: positive punishment of pressing", "Food is added, so A is positive, and B's pressing increases."),
   ("Both are positive reinforcement of lever-pressing", "B removes something, so it's negative.")], 0,
  "Reinforcement increases behaviour; positive adds, negative removes.")
q(D, "manipulate", "After extinction, a dog no longer salivates to the bell. Two days later the bell rings and the dog salivates weakly. What does this show?",
  [("Spontaneous recovery: the learning was suppressed, not erased", "It shows learning is a relatively permanent change."),
   ("Stimulus generalisation to a similar-sounding bell", "It's the same bell, not a similar one."),
   ("Higher-order conditioning with a new stimulus", "No new stimulus was paired with the CS."),
   ("Extinction never really happened in the first place", "It did happen; the response returns after a rest.")], 0,
  "Spontaneous recovery is evidence that extinction doesn't delete the original learning.")
q(D, "multi", "Which are examples of NEGATIVE reinforcement?",
  [("Taking paracetamol makes a headache go away, so you take it again next time", "Correct: removing pain increases the behaviour."),
   ("Buckling your seat belt stops the car's beeping, so you buckle up sooner", "Correct: removing the noise increases the behaviour."),
   ("Losing phone time after shouting at your sister", "Wrong: that's negative punishment (removal decreases the behaviour)."),
   ("Getting a fine for speeding", "Wrong: that's positive punishment.")], [0, 1],
  "Negative reinforcement removes something unpleasant, and the behaviour INCREASES.")
q(D, "multi", "Which schedules of reinforcement produce steady responding with no pause after each reinforcement?",
  [("Variable ratio", "Correct: unpredictable number of responses, so no pause."),
   ("Variable interval", "Correct: unpredictable timing, so steady responding."),
   ("Fixed interval", "Wrong: it gives a scalloped pattern with a pause after reinforcement."),
   ("Fixed ratio", "Wrong: it gives a stair-step pattern with a short pause after each reward.")], [0, 1],
  "Variable schedules = no pause; fixed schedules = pause after reinforcement.")

# ---------- Learning 2 ----------
D = "Learning 2"
q(D, "twocase", "In Tolman's maze study, Group 1 was rewarded every day; Group 2 only from Day 11. After Day 11, Group 2's errors dropped almost at once to Group 1's level. What explains this?",
  [("Group 2 had learned the maze unrewarded; reward made them show it", "Latent learning: hidden until there was a reason to use it."),
   ("Group 2 learned the maze in one day because their reward was larger", "One day isn't enough to learn the whole maze from scratch."),
   ("Group 2 gained insight on Day 11 without any earlier learning", "Their earlier exploration is what made the quick drop possible."),
   ("Group 2 was shaped through successive approximations", "No step-by-step reinforcement was used.")], 0,
  "Latent learning separates learning from performance.")
q(D, "multi", "Which findings came from Bandura's Bobo doll studies?",
  [("Children copied aggressive acts they had only watched", "Correct: observational learning."),
   ("Children who saw the model punished imitated less at first", "Correct."),
   ("Offered a reward later, children who saw the model punished could still imitate", "Correct: the learning/performance distinction."),
   ("Children imitated only when they themselves had been rewarded for it", "Wrong: they imitated without being rewarded themselves.")], [0, 1, 2],
  "Watching is enough to learn; consequences to the model affect performance.")
q(D, "twocase", "A cat in a puzzle box escapes a little faster on each trial. A chimpanzee sits for a while, then suddenly stacks boxes to reach a banana. Which pairing is correct?",
  [("Cat: trial and error (law of effect); chimp: insight", "Gradual improvement vs a sudden 'aha'."),
   ("Cat: insight; chimp: trial and error (law of effect)", "Swapped."),
   ("Both are insight learning, shown at different speeds", "The cat's gradual improvement isn't sudden."),
   ("Both are latent learning, shown once it was useful", "Neither learning was hidden and then shown.")], 0,
  "Gradual = trial and error (Thorndike); sudden = insight (Köhler).")
q(D, "manipulate", "Dogs that first had shocks they couldn't escape are later put in a box where jumping a low barrier ends the shock. What is predicted?",
  [("They don't try, having learned their actions don't matter", "Learned helplessness: an expectation of no control."),
   ("They escape faster than dogs with no earlier shocks", "Earlier inescapable shock makes escaping less likely."),
   ("They escape normally, because the new box is different", "The learned expectation carries over."),
   ("They escape only after being shaped step by step", "Seligman's dogs simply stopped trying.")], 0,
  "Learned helplessness is a learned expectation, not a lack of ability.")
q(D, "multi", "According to Bandura, which are needed for observational learning to show in behaviour?",
  [("Attention to the model", "Correct."),
   ("Memory (retention) of what the model did", "Correct."),
   ("Being able to imitate (reproduce) the behaviour", "Correct."),
   ("Being directly reinforced each time you try it", "Wrong: motivation matters, but direct reinforcement of each attempt isn't required.")], [0, 1, 2],
  "Attention, memory, imitation and motivation are Bandura's four elements.")

# ---------- Language & Thought ----------
D = "Language & Thought"
q(D, "groups", "Group 1 looks at real objects; Group 2 imagines the same objects with eyes closed. What will brain imaging show?",
  [("Both use the visual cortex: Group 1 stronger and bottom-up, Group 2 weaker and top-down", "Perception and imagery share areas, but perception is stronger and bottom-up."),
   ("Only Group 1 activates the visual cortex; imagery uses only the frontal lobes", "Imagery also activates the visual cortex."),
   ("Group 2 shows stronger visual cortex activity, because imagining takes more effort", "Perception gives the stronger visual cortex activity."),
   ("Both show identical visual cortex activity and the same direction of processing", "Imagery is top-down; perception is bottom-up.")], 0,
  "Imagery borrows the perceptual system but runs it top-down and more weakly.")
q(D, "multi", "Which are examples of the availability heuristic?",
  [("Thinking plane crashes are common after a week of crash news", "Correct: easy-to-recall examples feel more likely."),
   ("Believing shark attacks are frequent after watching a shark film", "Correct."),
   ("Assuming a man in a lab coat must be a doctor", "Wrong: that's the representativeness heuristic."),
   ("Using the quadratic formula to solve an equation", "Wrong: that's an algorithm.")], [0, 1],
  "Availability = how easily examples come to mind; representativeness = how well something fits a category.")
q(D, "twocase", "Student A keeps using a method that worked last time, even though this problem needs a different one. Student B can't think of using a coin to turn a screw. Which pairing is correct?",
  [("A: mental set; B: functional fixedness", "A sticks to an old strategy; B sees the coin only as money."),
   ("A: functional fixedness; B: mental set", "Swapped."),
   ("A: confirmation bias; B: mental set", "A isn't seeking evidence for a belief."),
   ("Both are confirmation bias", "Neither student is filtering evidence to fit a belief.")], 0,
  "Mental set = old strategies; functional fixedness = typical uses of objects.")
q(D, "theory", "Dani speakers, who have only two colour words, still perceive and remember colours like English speakers. Which view does this support?",
  [("Cognitive universalism: concepts are shared across languages", "Language didn't limit their colour concepts."),
   ("Linguistic relativity: language controls thought", "The finding goes against the strong Sapir-Whorf claim."),
   ("Vygotsky's view that language comes first, then the concepts", "The Dani had the concepts without the words."),
   ("Language and thought are exactly the same thing", "The finding shows thought can go beyond vocabulary.")], 0,
  "The Dani and the Inuit 'snow' myth both count against strong linguistic relativity.")
q(D, "multi", "Which describe telegraphic speech?",
  [("Short sentences with only the essential words, e.g. 'Mummy go'", "Correct."),
   ("Appears at around one and a half years", "Correct."),
   ("Uses full grammar, including small words like 'the' and 'is'", "Wrong: those are left out."),
   ("Uses only single words such as 'Milk!'", "Wrong: that's the earlier one-word (holophrase) stage.")], [0, 1],
  "Telegraphic speech sits between one-word speech and whole sentences.")

# ---------- build ----------
P = ROOT / "exam-mcq.json"
bank = [m for m in json.loads(P.read_text()) if not m["id"].startswith("xg-")]
for i, m in enumerate(Q, 1):
    assert len(m["opts"]) == 4 and len(set(m["opts"])) == 4 and len(m["oexp"]) == 4, m["q"][:50]
    bank.append({"id": f"xg-{i}", **m})
P.write_text(json.dumps(bank, ensure_ascii=False, indent=1))
from collections import Counter
print(len(Q), "questions;", Counter(m["type"] for m in Q), Counter(m["deck"] for m in Q))
