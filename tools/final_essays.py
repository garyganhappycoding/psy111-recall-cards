"""Final-exam scope essays (Modules 2 & 3): adds e25–e28. Idempotent."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
def part(label, q, pts): return {"label": label, "q": q, "marks": sum(m for _, m in pts), "model": " ".join(t for t, _ in pts), "points": [{"t": t, "m": m} for t, m in pts]}
E = []
E.append({"id": "e25", "type": "A", "title": "Auntie Mei's two prescriptions", "decks": ["Synapses"],
 "scenario": "Auntie Mei, 52, runs a laundrette in Subang. For months she has felt low, slept badly and lost her appetite. Her doctor prescribes an SSRI and explains: 'Your brain cells talk to each other with chemicals. This tablet keeps more of one mood chemical in the gap between them.' Her neighbour says her own antidepressant 'stops an enzyme from destroying the mood chemicals' and asks whether it is 'the same thing'. Because Auntie Mei is also very anxious at night, the doctor adds a short course of a benzodiazepine, saying it 'boosts the brain's natural brake chemical, so busy brain cells calm down'. Auntie Mei's son, a biology student, draws her a diagram of two neurons with a gap between them and asks her to imagine a message travelling from one to the next.",
 "parts": [
  part("(a)", "Explain how a message is passed from one neuron to the next at a chemical synapse, using the son's diagram as a starting point.", [
   ("The synapse is the site where impulses pass between neurons; the presynaptic neuron sends, the postsynaptic neuron receives, across the synaptic cleft (the 'gap' in the diagram).", 2),
   ("An action potential reaches the axon terminal and calcium enters; neurotransmitter stored in synaptic vesicles is released into the cleft by exocytosis.", 2),
   ("The neurotransmitter crosses the cleft and binds to receptor sites shaped to fit it on the postsynaptic membrane, opening ion channels and producing an EPSP or IPSP.", 2),
   ("The neurotransmitter is then cleared by reuptake into the presynaptic terminal or by enzymatic degradation, so the next message can occur.", 2)]),
  part("(b)", "Compare how Auntie Mei's SSRI and her neighbour's MAOI increase 'mood chemicals' at the synapse, and name the neurotransmitter most relevant to her symptoms.", [
   ("Serotonin (5-HT) is linked to sleep, mood, anxiety and appetite, matching her low mood, poor sleep and lost appetite.", 2),
   ("SSRI: selectively blocks the reuptake of serotonin, so more serotonin stays in the cleft and keeps acting on receptors.", 2),
   ("MAOI: blocks monoamine oxidase, the enzyme that breaks down serotonin, dopamine and norepinephrine, so less is degraded.", 2),
   ("Comparison: both raise neurotransmitter levels in the synapse, but at different clearing steps (reuptake vs enzymatic degradation), so the neighbour is only partly right that they are 'the same'.", 1)]),
  part("(c)", "Explain the doctor's statement that the benzodiazepine 'boosts the brain's natural brake chemical', using the terms agonist, IPSP and summation.", [
   ("The 'brake chemical' is GABA, the major inhibitory neurotransmitter; a benzodiazepine is a GABA agonist because it enhances GABA's effect at the receptor.", 2),
   ("More GABA activity produces IPSPs: temporary hyperpolarisation (e.g. chloride entering), making the neuron less likely to fire.", 2),
   ("Whether a neuron fires depends on the ratio of EPSPs to IPSPs summed over time and space; extra IPSPs tip the balance away from firing, so busy circuits calm down.", 1)])],
 "tips": "Part (a) is a sequence: write it step by step in the correct order. In (b) name the neurotransmitter and link it to her symptoms before comparing the drugs. In (c) define agonist precisely; mixing it up with antagonist is a common error.",
 "total": 20})
E.append({"id": "e26", "type": "B", "title": "Red packets and green afterimages", "decks": ["Sensation & Perception"],
 "scenario": "At Chinese New Year, Wei Ming, 20, helps his younger brother Wei Jie sort red packets. Wei Jie keeps mixing up the red packets with the green ones and says they look 'the same muddy colour', although he can tell blue from yellow without any trouble. Later, Wei Ming stares at a bright green packet under the lamp for a full minute while chatting, then looks at the white wall and sees a pinkish-red patch floating there. Their cousin, a psychology student, says: 'One theory of colour vision explains your brother, a different one explains your red patch.' Wei Ming wonders which theory is actually correct.",
 "parts": [
  part("(a)", "Explain the trichromatic theory and use it to account for Wei Jie's difficulty.", [
   ("Trichromatic theory (Young, 1802; modified by Helmholtz, 1852): colour vision depends on three types of cones, sensitive to short (blue-violet), medium (green) and long (green-yellow) wavelengths.", 2),
   ("The brain works out colour from the relative activity across the three cone types.", 2),
   ("Wei Jie probably has a dichromatic deficiency such as protanopia or deuteranopia (red or green cones not working), so he can't tell red from green but still separates blue from yellow; it is caused by defective cones, usually genetic.", 2)]),
  part("(b)", "Explain the opponent-process theory and use it to account for Wei Ming's afterimage.", [
   ("Opponent-process theory (Hering, 1874): visual neurons are excited by one colour and inhibited by its opponent, in pairs red–green and blue–yellow.", 2),
   ("Staring at green for a minute fatigues the green-responding cells.", 2),
   ("When he looks at the white wall, the opponent red cells are relatively more active, so he sees a red afterimage.", 2)]),
  part("(c)", "Evaluate which theory is correct, using both observations in the scenario.", [
   ("Trichromatic theory explains colour deficiencies but cannot explain afterimages in the opponent colour.", 2),
   ("Opponent-process theory explains afterimages and the red–green / blue–yellow pairing in deficiencies, but not why there are three cone types.", 2),
   ("Judgement: both are needed; trichromatic processing works at the level of the cones in the retina, opponent processing at the level of later visual neurons.", 2),
   ("Uses evidence: e.g. neurons excited by red and inhibited by green (and blue vs yellow) have been found, supporting opponent coding after the cones.", 2)])],
 "tips": "Keep each theory in its own paragraph with its researcher and date, then apply it to ONE observation. Part (c) earns marks for saying where in the visual system each theory works, not just 'both are right'.",
 "total": 20})
E.append({"id": "e27", "type": "C", "title": "The tuition centre's revision plan", "decks": ["Memory"],
 "scenario": "Puan Aisyah runs a tuition centre in Kajang. Her Form 5 pupils prepare for Biology by reading notes aloud over and over the night before each test, usually with music playing, and they often study in the canteen but sit tests in a silent hall. Many pupils say, 'I can recognise the answer when I see it, but I go blank in the structured questions.' They remember the first and last topics in each chapter but mix up the middle ones, and pupils who switched from the old syllabus keep writing old definitions. Puan Aisyah asks you to design a better revision programme.",
 "parts": [
  part("(a)", "Analyse why the pupils' current revision habits lead to poor recall, using at least THREE memory concepts.", [
   ("Rote/maintenance rehearsal (repeating aloud) is shallow processing; the levels-of-processing model predicts weaker LTM than semantic (meaning-based) processing.", 2),
   ("Cramming is massed practice; distributed practice gives better retrieval, and the forgetting curve shows fast loss soon after learning.", 2),
   ("Recognition is easier than recall because it matches stored information to cues; structured questions need recall with few external cues, so weak retrieval cues lead to 'going blank'.", 1),
   ("Serial position effect explains good memory for first and last topics (primacy, recency) but poor middle topics; old definitions interfering with new ones is proactive interference.", 1)]),
  part("(b)", "Design a four-week revision programme for the pupils using at least FOUR memory principles. Justify each step.", [
   ("Distributed practice: short, spaced sessions across the four weeks instead of one night, to beat the forgetting curve.", 2),
   ("Elaborative rehearsal / deep processing: explain concepts in their own words, make examples and links, which adds retrieval cues.", 2),
   ("Practise recall, not just recognition: self-testing with structured questions and blank-page recall.", 2),
   ("Encoding specificity: revise in quiet conditions similar to the exam hall (context-dependent learning).", 2),
   ("Address the middle topics and interference: vary topic order so middle topics get primacy/recency; directly contrast old vs new syllabus definitions; use chunking for long lists.", 2)]),
  part("(c)", "Anticipate ONE problem with your programme and explain how you would deal with it.", [
   ("Identifies a realistic problem, e.g. pupils find spaced self-testing harder and feel they learn less, or abandon it before results show.", 2),
   ("Gives a principled solution, e.g. track recall scores weekly so pupils see improvement, keep sessions short, or reinforce attendance.", 2)])],
 "tips": "In (a), connect each habit in the scenario to one named concept. In (b), give each step a principle, a concrete action and a reason. A table-like paragraph per principle is easy for markers to award.",
 "total": 20})
E.append({"id": "e28", "type": "D", "title": "The orientation-week egg drop", "decks": ["Language & Thought", "Learning 2"],
 "scenario": "During HELP orientation week, groups of five must build a device so that a raw egg survives a drop from the second floor, using only straws, rubber bands, a plastic bag, a paper cup and tape. Hafiz's group keeps building straw towers like the one that worked in his school competition, even after two eggs break. Nobody thinks of using the plastic bag as anything but a bag for rubbish. Nadia insists their tower design is fine and points only to the photos of towers that won online. After lunch, Jun Wei, who had been quietly watching another group test a parachute, suddenly says, 'Wait — the bag is a parachute!' and the group builds one in ten minutes. The next day, even groups that hadn't seen the parachute copy it after the organisers praise it on stage.",
 "parts": [
  part("(a)", "Language & Thought: Identify and explain THREE barriers to problem-solving shown by the group.", [
   ("Mental set: persisting with a pattern that worked before (Hafiz's school tower) even after it fails.", 2),
   ("Functional fixedness: seeing the plastic bag only in terms of its typical function (rubbish), not as a parachute.", 2),
   ("Confirmation bias: Nadia seeks evidence that fits her belief (winning tower photos) and ignores the broken eggs.", 2)]),
  part("(b)", "Learning 2: Explain Jun Wei's breakthrough using insight learning, and discuss whether observational learning also played a part.", [
   ("Insight: the sudden perception of relationships among parts of a problem ('aha'), often after a pause or while thinking of other things, like Köhler's chimpanzees stacking boxes.", 2),
   ("It wasn't gradual trial and error: the solution came quickly after lunch.", 1),
   ("Observational learning: Jun Wei had paid attention to another group's parachute, so watching a model may have supplied the idea (attention and memory/retention).", 2),
   ("Balanced point: insight is still involved because he had to see the bag as the missing part of their own problem.", 1)]),
  part("(c)", "Learning 2: Explain why other groups copied the parachute the next day, using Bandura's elements of observational learning.", [
   ("Attention: the praise on stage made the parachute model distinctive.", 1),
   ("Memory/retention and imitation/motor reproduction: the design is simple to remember and build.", 1),
   ("Motivation: a model that is rewarded (praised) raises the desire to imitate, as in Bobo doll studies where children copied rewarded models.", 2)]),
  part("(d)", "Recommend TWO strategies the organisers could teach next year to help groups think more creatively, justifying each.", [
   ("Divergent thinking strategies such as brainstorming or mind-mapping: generate many uses for each material before building, which directly counters functional fixedness.", 2),
   ("Problem-solving strategies such as subgoals or working backward from the goal ('slow the fall'), or deliberately testing evidence against the group's belief, to counter mental set and confirmation bias.", 2)])],
 "tips": "Cross-chapter questions reward using the right chapter's terms in each part. Quote one scenario detail per concept, and in (b) weigh insight against observational learning instead of naming only one.",
 "total": 20})
for e in E: assert sum(p["marks"] for p in e["parts"]) == e["total"], (e["id"], sum(p["marks"] for p in e["parts"]))
P = ROOT / "essays.json"
bank = [e for e in json.loads(P.read_text()) if e["id"] not in {x["id"] for x in E}] + E
P.write_text(json.dumps(bank, ensure_ascii=False, indent=1))
print(len(bank), "essays")
