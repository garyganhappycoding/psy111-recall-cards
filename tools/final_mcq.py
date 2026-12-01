"""Final-exam scope (Modules 2 & 3) — extra exam MCQs in new formats so papers vary more.
New formats: definition, roman (I/II/III combinations), sequence, false (which is FALSE), match (correct pairing),
analogy, assertion (statement + reason), data (interpret results), cross (links two chapters).
Run: python3 tools/final_mcq.py   (idempotent: replaces all xf-* questions)"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
AR = ["Both are true, and the reason explains the statement",
      "Both are true, but the reason does not explain the statement",
      "The statement is true, but the reason is false",
      "The statement is false, but the reason is true"]
Q = []
def q(deck, typ, text, opts, a, why): Q.append(dict(deck=deck, type=typ, q=text, opts=opts, a=a, why=why))

# ---------------- Nerve Cells ----------------
D = "Nerve Cells"
q(D,"definition","Which glial cell builds the myelin sheath around axons in the peripheral nervous system and can help a damaged nerve repair itself?",
  ["Schwann cell","Oligodendrocyte","Astrocyte","Microglia"],0,
  "Schwann cells myelinate axons in the PNS and can reconnect and repair. Oligodendrocytes do the same job in the CNS but damage there is more likely to be permanent.")
q(D,"roman","Which statements about the sodium-potassium pump are correct?\nI. It pushes 3 sodium ions out and draws 2 potassium ions in.\nII. It needs energy (ATP) to work.\nIII. It causes the depolarisation phase of the action potential.",
  ["I and II only","I and III only","II and III only","I, II and III"],0,
  "Depolarisation happens when sodium rushes IN through opened sodium channels. The pump works afterwards, using ATP, to restore the resting potential.")
q(D,"sequence","Which sequence of events during an action potential is correct?",
  ["Na⁺ channels open, Na⁺ rushes in → Na⁺ channels close at the peak → K⁺ flows out → hyperpolarisation → pump restores rest",
   "K⁺ channels open, K⁺ rushes in → Na⁺ flows out → depolarisation → hyperpolarisation → pump restores rest",
   "Na⁺ rushes in → hyperpolarisation → K⁺ channels open, K⁺ flows out → depolarisation → pump restores rest",
   "Pump pushes Na⁺ into the cell → depolarisation → K⁺ channels close at the peak → neuron returns to rest"],0,
  "Sodium entry depolarises the neuron; at the peak sodium channels close while potassium channels stay open; potassium leaving overshoots below rest (hyperpolarisation); the pump then restores −70 mV.")
q(D,"false","Which statement about action potentials is FALSE?",
  ["A stronger stimulus produces a larger action potential",
   "The action potential begins at the axon hillock",
   "Stimulus strength is coded by how often neurons fire",
   "No stimulus can trigger firing in the absolute refractory period"],0,
  "All-or-none law: action potentials are the same size within a neuron. Strength is signalled by firing frequency and by the number of neurons firing.")
q(D,"match","Which pairing of neuron type and description is correct?",
  ["Afferent neuron: carries sensory information towards the CNS",
   "Efferent neuron: carries touch information from skin to the brain",
   "Interneuron: carries commands straight from the brain to the eyes",
   "Motor neuron: carries pain information from the skin to the CNS"],0,
  "Afferent = arriving (sensory neurons into the CNS). Efferent = exiting (motor neurons from the CNS to muscles). Interneurons sit in the spinal cord/brain linking the two.")
q(D,"analogy","Oligodendrocyte is to the central nervous system as ______ is to the peripheral nervous system.",
  ["Schwann cell","Astrocyte","Radial glia","Microglia"],0,
  "Both build myelin; oligodendrocytes in the CNS, Schwann cells in the PNS.")
q(D,"data","A recording shows a neuron's membrane at −70 mV, rising to +40 mV, dropping to −80 mV, then settling back at −70 mV. What does the −80 mV reading show?",
  ["Hyperpolarisation: K⁺ has flowed out past the resting level",
   "Depolarisation: Na⁺ is still rushing into the neuron",
   "The threshold of excitement has just been reached",
   "The resting potential with all channels fully closed"],0,
  "−70 mV is rest, +40 mV the peak of depolarisation. Going below rest (−80 mV) is hyperpolarisation caused by potassium leaving the cell.")
q(D,"assertion","Statement: Myelinated axons conduct action potentials faster than unmyelinated axons.\nReason: The action potential is regenerated only at the nodes of Ranvier, so it 'jumps' along the axon.",
  AR,0,"Saltatory conduction (jumping from node to node) is exactly why myelin speeds up conduction, so the reason explains the statement.")
q(D,"definition","What is the name for the state of a neuron that is not firing, with the inside charged at about −70 mV?",
  ["Resting potential","Action potential","Threshold of excitement","Relative refractory period"],0,
  "At resting potential the inside is negative (−70 mV), sodium and potassium channels are closed, and the gradient sets the stage for a fast action potential.")
q(D,"cross","When Aina touches a hot kettle, which pathway carries the signal in her spinal reflex? (Nerve Cells + Nervous System)",
  ["Sensory neuron → interneuron → motor neuron","Motor neuron → interneuron → sensory neuron",
   "Interneuron → sensory neuron → motor neuron","Sensory neuron → motor neuron → interneuron"],0,
  "Sensory (afferent) neurons bring the signal to the spinal cord's grey matter, interneurons relay it, and motor (efferent) neurons move the muscles — before the brain is involved.")
q(D,"predict","A toxin keeps sodium channels open after the peak of the action potential. What is the most likely result?",
  ["The neuron stays depolarised longer and struggles to return to rest",
   "The neuron hyperpolarises much faster than it normally would",
   "Each action potential becomes bigger than the one before it",
   "The sodium-potassium pump no longer needs any energy to work"],0,
  "Sodium channels normally close at the peak so potassium can repolarise the cell. If sodium keeps flowing in, the cell stays positive and can't reset normally.")
q(D,"roman","Which statements about radial glia are correct?\nI. They guide the migration of neurons during early brain development.\nII. Most of them later turn into neurons.\nIII. They build the myelin sheath in the adult brain.",
  ["I and II only","I and III only","II and III only","I, II and III"],0,
  "Radial glia guide neuron migration and axon/dendrite growth, and most later become neurons. Myelin is built by oligodendrocytes and Schwann cells.")
q(D,"definition","Which researcher first theorised that the individual cells of the nervous system remain separate from each other?",
  ["Santiago Ramón y Cajal","Charles Sherrington","Otto Loewi","Ivan Pavlov"],0,
  "Cajal proposed that neurons are separate cells. Sherrington later named the gap (synapse) and Loewi showed transmission across it is chemical.")
q(D,"predict","During the relative refractory period, what is needed to make a neuron fire again?",
  ["A stronger-than-usual stimulus","No stimulus: it fires by itself",
   "Nothing; firing is impossible","A weaker-than-usual stimulus"],0,
  "Absolute refractory: firing is impossible. Relative refractory: firing is possible but only with a stronger-than-usual stimulus.")
q(D,"evidence","Why do sodium and potassium ions need channels or pumps to cross a neuron's membrane, while some molecules pass freely?",
  ["The membrane is semipermeable, letting only some molecules through",
   "The membrane is fully impermeable, so nothing can ever cross it",
   "The nucleus decides which ions may enter or leave the neuron",
   "Myelin covers the whole membrane and blocks every ion"],0,
  "A semipermeable membrane lets some molecules pass freely; charged ions like Na⁺ and K⁺ need gated channels or the pump.")

# ---------------- Synapses ----------------
D = "Synapses"
q(D,"sequence","Which sequence describes chemical transmission at a synapse?",
  ["Action potential reaches terminal → calcium enters → exocytosis → binding to receptors → reuptake or breakdown",
   "Calcium enters → receptors bind → action potential reaches terminal → exocytosis → reuptake or breakdown",
   "Exocytosis → action potential reaches terminal → reuptake → calcium enters → binding to receptors",
   "Action potential reaches terminal → reuptake → calcium enters → binding to receptors → exocytosis"],0,
  "The action potential lets calcium into the terminal, which releases transmitter (exocytosis). It crosses the cleft, binds receptors, then is cleared by reuptake or enzymatic degradation.")
q(D,"roman","Which statements describe ionotropic effects?\nI. They are very fast (under about 1 ms).\nII. They work through G-proteins and second messengers such as cyclic AMP.\nIII. They suit information that must update quickly, such as vision.",
  ["I and III only","I and II only","II and III only","I, II and III"],0,
  "Ionotropic receptors open ion channels directly: fast and short, good for vision. G-proteins and second messengers are metabotropic (slower, longer-lasting).")
q(D,"match","Which neurotransmitter–function pairing is correct?",
  ["Glutamate: major excitatory; learning and memory","GABA: major excitatory; learning and plasticity",
   "Serotonin: mainly controls skeletal muscle movement","Endorphins: raise arousal and speed up the heart"],0,
  "Glutamate is the major excitatory transmitter (learning, memory, plasticity). GABA is the major inhibitory one; serotonin is sleep/mood/appetite; endorphins relieve pain.")
q(D,"false","Which statement about IPSPs is FALSE?",
  ["They make the postsynaptic neuron more likely to fire","They are a temporary hyperpolarisation of the membrane",
   "They can happen when chloride ions enter the cell","They act as an active brake that suppresses excitation"],0,
  "IPSPs push the membrane further from threshold, so they make firing LESS likely. EPSPs make firing more likely.")
q(D,"definition","What is the term for the release of neurotransmitter from the presynaptic terminal into the synaptic cleft?",
  ["Exocytosis","Reuptake","Enzymatic degradation","Spatial summation"],0,
  "Exocytosis = excretion of neurotransmitter from the terminal into the cleft, triggered by calcium entry.")
q(D,"scenario","A postsynaptic neuron receives weak EPSPs at the same moment from four different synapses and fires, although any one of them alone would not have been enough. Which process is this?",
  ["Spatial summation","Temporal summation","Negative feedback","Reuptake"],0,
  "Input from several LOCATIONS adding up = spatial summation. Repeated input from one place over a short time = temporal summation.")
q(D,"analogy","SSRI is to reuptake as MAOI is to ______.",
  ["enzymatic degradation","exocytosis into the cleft","binding at the receptor","calcium entry to the terminal"],0,
  "SSRIs block serotonin reuptake. MAOIs block monoamine oxidase, the enzyme that breaks down serotonin, dopamine and norepinephrine.")
q(D,"assertion","Statement: Antipsychotic drugs are dopamine antagonists.\nReason: An antagonist mimics or enhances a neurotransmitter's effect at the receptor.",
  AR,2,"The statement is correct, but the reason defines an AGONIST. An antagonist blocks or reduces the cell's response.")
q(D,"scenario","Late at night Danial feels sleepy as a hormone from a small gland in his brain rises. Which hormone and gland?",
  ["Melatonin from the pineal gland","Oxytocin from the posterior pituitary",
   "Cortisol from the adrenal cortex","Insulin from the pancreas"],0,
  "The pineal gland releases melatonin, linked to sleepiness. Cortisol raises blood sugar and metabolism; oxytocin is for contractions and milk release.")
q(D,"data","When thyroid hormone in the blood rises too high, the hypothalamus and pituitary send weaker signals, so the thyroid makes less. What is this an example of?",
  ["Negative feedback","Temporal summation","Spontaneous recovery","Enzymatic degradation"],0,
  "Negative feedback: a product feeds back to reduce its own production, bringing levels back to normal (hypothalamus → pituitary → thyroid loop).")
q(D,"roman","Which of these were Sherrington's findings from studying reflexes in dogs?\nI. Reflexes are slower than conduction along an axon.\nII. Several weak stimuli close together give a stronger reflex than one.\nIII. As one set of muscles relaxes, another set becomes excited.\nIV. Fluid from one heart could slow another heart.",
  ["I, II and III only","I, II and IV only","II, III and IV only","I, II, III and IV"],0,
  "Statement IV is Loewi's frog-heart experiment, which showed transmission is chemical. Sherrington's three findings suggested special processes at the synapse.")
q(D,"predict","A neurotransmitter binds to a receptor that releases a G-protein and raises cyclic AMP inside the cell. What kind of effect should follow?",
  ["A slower effect that can last seconds to minutes","An instant effect lasting only about 5 ms",
   "Only the immediate opening of a ligand-gated channel","Breakdown of the transmitter by the enzyme MAO"],0,
  "G-protein and second messenger = metabotropic: slower (~30 ms) but long-lasting, suited to taste, smell and attention.")
q(D,"evidence","How do hormones differ from neurotransmitters?",
  ["Hormones travel in the blood and cause longer-lasting changes",
   "Hormones cross only the synaptic cleft between two neurons",
   "Hormones always act faster than any neurotransmitter can",
   "Hormones are stored in synaptic vesicles in axon terminals"],0,
  "Hormones are secreted by glands and carried by the blood to distant organs, triggering long-lasting changes. Neurotransmitters act locally across the cleft.")
q(D,"cross","Repeated stimulation makes synapses in the hippocampus more numerous and more sensitive (long-term potentiation). Which neurotransmitter is most closely linked to this learning and plasticity? (Synapses + Memory)",
  ["Glutamate","GABA","Melatonin","Endorphins"],0,
  "Glutamate is the major excitatory transmitter for learning, memory and plasticity. Melatonin is a hormone; GABA is inhibitory; endorphins relieve pain.")
q(D,"false","Which statement about acetylcholine (ACh) is FALSE?",
  ["It speeds up the heart muscle","It makes skeletal muscles contract",
   "It plays a role in memory in the hippocampus","It can be excitatory or inhibitory"],0,
  "ACh stimulates skeletal muscle but SLOWS heart muscle (remember Loewi's vagus nerve slowing the frog heart).")

# ---------------- Nervous System ----------------
D = "Nervous System"
q(D,"definition","In the lecture's description of brain planes, which plane gives 'side-to-side' slices?",
  ["Sagittal plane","Coronal plane","Horizontal plane","Lateral plane"],0,
  "Coronal = front-to-back slices; horizontal = top-to-bottom slices; sagittal = side-to-side slices.")
q(D,"analogy","Rostral is to the nose as caudal is to the ______.",
  ["tail","top of the head","stomach","middle of the body"],0,
  "Rostral = towards the nose; caudal = towards the tail. Dorsal = back/top of the head; ventral = stomach; medial = middle.")
q(D,"match","Which structure–function pairing is correct?",
  ["Reticular formation: attention, alertness and arousal","Pons: breathing, swallowing and heart rate",
   "Thalamus: hunger, thirst and body temperature","Superior colliculus: processing of hearing"],0,
  "Breathing/heart rate = medulla; hunger/temperature = hypothalamus; superior colliculus = vision (inferior colliculus = hearing).")
q(D,"roman","Which statements about the thalamus are correct?\nI. It relays most sensory information to the cortex.\nII. Smell information must pass through it first.\nIII. Damage can cause loss or partial loss of sensations.",
  ["I and III only","I and II only","II and III only","I, II and III"],0,
  "The thalamus is the sensory relay station EXCEPT for smell, which goes straight to the olfactory bulbs.")
q(D,"sequence","Moving upward from the spinal cord, which order is correct?",
  ["Spinal cord → medulla → pons","Spinal cord → pons → medulla",
   "Medulla → spinal cord → pons","Pons → medulla → spinal cord"],0,
  "The medulla is the first swelling at the top of the spinal cord (lowest part of the brain); the pons is the larger swelling just above it.")
q(D,"scenario","After a stroke, Encik Rahman understands what his daughter says but speaks slowly, with great effort, and can't pronounce words accurately. Where is the damage most likely?",
  ["Broca's area, left frontal lobe","Wernicke's area, left temporal lobe",
   "Primary visual cortex, occipital lobe","Cerebellum, behind the pons"],0,
  "Broca's aphasia: comprehension intact but speech production impaired. Wernicke's aphasia is the reverse: fluent speech without meaning, poor understanding.")
q(D,"scenario","A doctor needs a structural scan to look for a tumour in a patient who has a metal plate in his skull. Which method fits best?",
  ["CT scan","MRI scan","fMRI scan","TMS"],0,
  "CT uses X-rays and is suitable with metal in the body; MRI and fMRI use strong magnets. TMS stimulates the brain rather than imaging it.")
q(D,"false","Which statement about the spinal cord is FALSE?",
  ["White matter in its centre holds the cell bodies for reflexes","Grey matter in its centre is packed with cell bodies and dendrites",
   "White matter is made mostly of myelinated axons","It communicates with sense organs and muscles below the head"],0,
  "The CENTRE is grey matter (cell bodies, dendrites, reflexes). White matter surrounds it and carries information up and along the cord.")
q(D,"assertion","Statement: Damage to the right parietal lobe may reduce touch sensation on the LEFT side of the body.\nReason: Each hemisphere mainly controls the opposite (contralateral) side of the body.",
  AR,0,"The somatosensory cortex is in the parietal lobe, and the contralateral organisation explains why right-side damage affects the left side.")
q(D,"predict","Neurons in the substantia nigra gradually die. Which problem is most likely?",
  ["Difficulty getting ready to move","Loss of hearing in both ears",
   "Inability to form new memories","Loss of the sense of smell"],0,
  "The substantia nigra gives rise to the dopamine pathway for readiness to move; its loss is linked to the movement problems of Parkinson's disease.")
q(D,"definition","Which structure signals the pituitary gland to change its hormone release?",
  ["Hypothalamus","Thalamus","Amygdala","Cingulate cortex"],0,
  "The hypothalamus sits just above the pituitary and controls it; it also regulates temperature, eating, drinking, sleep-wake and sexual behaviour.")
q(D,"data","A researcher wants to see which brain areas become more active while students solve maths problems, with clear spatial detail and no radioactive injection. Which method is best?",
  ["fMRI","PET","EEG","CT"],0,
  "fMRI tracks oxygenation with good spatial detail and no injection. PET needs radioactive glucose; EEG has poor spatial resolution; CT shows structure, not activity.")
q(D,"roman","Which belong to the peripheral nervous system?\nI. The somatic nervous system\nII. The autonomic nervous system\nIII. The spinal cord",
  ["I and II only","I and III only","II and III only","I, II and III"],0,
  "The CNS is the brain plus spinal cord. The PNS is everything else, divided into somatic and autonomic systems.")
q(D,"definition","What is the clear fluid that cushions the brain and stores hormones and nutrients?",
  ["Cerebrospinal fluid","Myelin sheath fluid","Grey matter tissue","Synaptic cleft fluid"],0,
  "Cerebrospinal fluid fills the four ventricles and the central canal of the spinal cord.")
q(D,"definition","The caudate nucleus, putamen and globus pallidus together form which structure, mainly involved in motor control?",
  ["Basal ganglia","Limbic system","Brain stem","Tectum"],0,
  "The basal ganglia are mainly for motor control, plus motor learning and executive functions.")
q(D,"cross","Bilal can recall his school days clearly but, after damage to his cerebellum, he fumbles skills he has done for years, like riding a motorbike. Which memory type is affected? (Nervous System + Memory)",
  ["Nondeclarative (procedural) memory","Declarative (episodic) memory",
   "Declarative (semantic) memory","Sensory (iconic) memory"],0,
  "The cerebellum stores learned reflexes, skills and habits — nondeclarative/procedural memory. His episodic and semantic memories are intact.")

# ---------------- Sensation & Perception ----------------
D = "Sensation & Perception"
q(D,"definition","What is the term for turning outside stimuli (such as light or sound waves) into neural activity?",
  ["Transduction","Perception","Sensory adaptation","Accommodation"],0,
  "Sensory receptors transduce physical energy into neural signals. Perception is the later organising and interpreting of those signals.")
q(D,"roman","Which statements about rods are correct?\nI. They work well in dim light.\nII. They are concentrated in the fovea.\nIII. They do not give colour vision.",
  ["I and III only","I and II only","II and III only","I, II and III"],0,
  "Rods: low-light, non-colour vision, concentrated in the periphery. Cones: colour and sharpness, concentrated in the fovea.")
q(D,"match","Which skin receptor is correctly matched to what it mainly detects?",
  ["Pacinian corpuscle: pressure","Meissner's corpuscle: temperature only",
   "Ruffini ending: sharp pain only","Organ of Corti: touch on the skin"],0,
  "Pacinian = pressure; Meissner = touch; Ruffini = pressure and stretching; free nerve endings = pain, touch and temperature. The organ of Corti is in the ear.")
q(D,"scenario","At karaoke, Aina slides from a low note to a high note while keeping the same loudness. Which property of the sound wave changed?",
  ["Frequency (pitch)","Amplitude (volume)","Purity (timbre)","Saturation"],0,
  "Wavelength/frequency → pitch; amplitude → volume; purity → timbre. Saturation is a property of colour, not sound.")
q(D,"predict","Two lights have exactly the same wavelength, but one looks much brighter. How do they differ?",
  ["In amplitude","In wavelength","In hue","In saturation"],0,
  "Brightness = amplitude of the light wave. Same wavelength means same hue (colour).")
q(D,"scenario","Ahmad cannot tell blue from yellow but sees red and green normally. Which type of colour vision deficiency fits?",
  ["Tritanopia","Protanopia","Deuteranopia","Monochromatism"],0,
  "Tritanopia = no blue cones, so blue and yellow are confused. Protanopia (red cones) and deuteranopia (green cones) cause red-green confusion.")
q(D,"evidence","Which theory proposes that the brain works out colour from the relative activity of three types of cones?",
  ["Young–Helmholtz trichromatic theory","Hering's opponent-process theory",
   "Gate-control theory","The Gestalt principle of similarity"],0,
  "Trichromatic theory: short, medium and long-wavelength cones. Opponent-process explains afterimages with red–green and blue–yellow pairs.")
q(D,"scenario","In a crowded group photo, Danial sees everyone in blue HELP shirts as one group and everyone in red as another, even though they are standing mixed together. Which principle is he using?",
  ["Similarity","Proximity","Closure","Continuity"],0,
  "They are NOT close together, so it isn't proximity; they look alike, so he groups them by similarity.")
q(D,"scenario","A logo shows a panda drawn with gaps in its outline, yet everyone sees a complete panda. Which principle explains this?",
  ["Closure","Contiguity","Figure-ground","Similarity"],0,
  "Closure: we complete figures that are incomplete. Contiguity is about events close together in TIME.")
q(D,"scenario","A 3D movie shows each eye a slightly different image, creating a strong sense of depth. Which cue is the movie using?",
  ["Binocular disparity","Convergence","Linear perspective","Accommodation"],0,
  "Binocular disparity = difference between the two eyes' images. Convergence is the muscular cue of the eyes turning inward.")
q(D,"scenario","From KL Tower, faraway hills look hazy and bluish, so they seem very distant. Which depth cue is this?",
  ["Aerial perspective","Texture gradient","Overlap","Motion parallax"],0,
  "Aerial perspective: farther objects look hazier. Texture gradient is about surfaces looking finer with distance.")
q(D,"false","Which statement about the sense of smell is FALSE?",
  ["Smell signals pass through the thalamus first, like vision","Olfactory receptors sit at the top of the nasal passage",
   "Signals go to the olfactory bulbs, then the amygdala","Like taste, smell is a chemical sense"],0,
  "Smell is the exception: it goes straight to the olfactory bulbs without passing through the thalamus.")
q(D,"scenario","An advert flashes 'Buy Milo' for 1 millisecond. It activates viewers' visual receptors, but nobody consciously notices it. What is the message?",
  ["A subliminal stimulus","A stimulus at the absolute threshold",
   "A just noticeable difference","An example of sensory adaptation"],0,
  "Subliminal stimuli are strong enough to activate receptors but below conscious awareness.")
q(D,"scenario","Mei Ling easily reads her friend's messy note 'Meet at the c_fe at 3' because they always meet at the same café. Which kind of processing is she using?",
  ["Top-down processing","Bottom-up processing","Sensory adaptation","Transduction"],0,
  "Using existing knowledge and expectations to fill in the whole = top-down. Building up from small features without context = bottom-up.")
q(D,"predict","When you stare at a still object, why doesn't the image fade from view through sensory adaptation?",
  ["Tiny eye movements (microsaccades) keep it moving","The brain habituates to the unchanging object",
   "The eyes converge more strongly on still objects","The lens keeps changing its thickness to refocus"],0,
  "Microsaccades keep shifting the image on the retina, so receptors keep responding.")
q(D,"cross","When Aina burns her finger, her pain receptors send the signal through which kind of neuron to her spinal cord? (Sensation + Nerve Cells)",
  ["Afferent (sensory) neuron","Efferent (motor) neuron","Interneuron only","Schwann cell"],0,
  "Free nerve endings detect pain and pass it along afferent (sensory) neurons into the CNS. A Schwann cell is a glial cell, not a neuron.")

# ---------------- Memory ----------------
D = "Memory"
q(D,"sequence","Which order matches the information-processing model of memory?",
  ["Sensory memory → short-term memory → long-term memory","Short-term memory → sensory memory → long-term memory",
   "Long-term memory → sensory memory → short-term memory","Sensory memory → long-term memory → short-term memory"],0,
  "Information enters through the senses (sensory memory), is held briefly while used (STM), then is stored more or less permanently (LTM).")
q(D,"roman","In Baddeley and Hitch's working memory model, which are the 'slave systems'?\nI. Phonological loop\nII. Visuo-spatial sketchpad\nIII. Episodic buffer\nIV. Central executive",
  ["I, II and III only","I, II and IV only","II, III and IV only","I, II, III and IV"],0,
  "The central executive is the controller; the phonological loop, visuo-spatial sketchpad and episodic buffer are the slave systems it controls.")
q(D,"match","Which memory store is matched with its correct duration?",
  ["Iconic memory: about a quarter of a second","Echoic memory: about 12 to 30 seconds",
   "Short-term memory: about a quarter of a second","Echoic memory: about a quarter of a second"],0,
  "Iconic ≈ ¼ second; echoic ≈ 2–4 seconds; STM ≈ 12–30 seconds without rehearsal.")
q(D,"scenario","At a noisy party, Aina is focused on her friend, yet she notices when someone across the room says her name. Which model explains this better?",
  ["Treisman's attenuation model","Broadbent's filter model",
   "The levels-of-processing model","The PDP model"],0,
  "Broadbent's filter blocks unattended messages fully, so she shouldn't hear her name. Treisman: unattended input is weakened, not blocked, so important words can still get through.")
q(D,"definition","Which model says memory processes take place at the same time over a large network of neural connections?",
  ["Parallel distributed processing model","Information-processing model",
   "Levels-of-processing model","Semantic network model"],0,
  "PDP = processes happen simultaneously (in parallel) across a network. The information-processing model uses three stages, like a computer.")
q(D,"evidence","People answer 'Is a canary a bird?' faster than 'Is a canary an animal?'. Which model best explains this?",
  ["Semantic network model","Information-processing model",
   "Working memory model","Memory trace decay theory"],0,
  "In a semantic network, related concepts are stored closer together; 'bird' is nearer to 'canary' than 'animal' is, so it's retrieved faster.")
q(D,"scenario","Danial revised for his test after drinking three cups of kopi. He finds he recalls the material best when he has had kopi again before the test. Which effect is this?",
  ["State-dependent learning","Context-dependent learning","Flashbulb memory","Misinformation effect"],0,
  "Same physiological/psychological state at encoding and retrieval = state-dependent. Same physical place = context-dependent. Both are encoding specificity.")
q(D,"scenario","After learning Japanese this semester, Mei Ling struggles to recall the Korean words she learned last year. Which type of interference is this?",
  ["Retroactive interference","Proactive interference","Encoding failure","Memory trace decay"],0,
  "Retroactive: NEW learning (Japanese) interferes with retrieving OLD information (Korean). Proactive is old interfering with new.")
q(D,"false","Which statement about false memories is FALSE?",
  ["They can be implanted for any event, however implausible","They can be created through other people's suggestion",
   "Misleading questions after an event can alter the memory","Each retrieval can be influenced by newer information"],0,
  "False memories must be plausible; they can't be created for just anything.")
q(D,"data","Which description matches Ebbinghaus's forgetting curve?",
  ["Very fast loss in the first hour, then a gradual taper","A steady loss at exactly the same rate every day",
   "Little loss for a week, then a sudden steep drop","Almost no loss at all for well-learned material"],0,
  "Ebbinghaus found forgetting is fastest soon after learning and then levels off.")
q(D,"predict","Kumar studies 6 hours the night before the exam; Aina studies 1 hour a day for 6 days. Assuming equal ability, who will likely retrieve more, and why?",
  ["Aina, because spaced (distributed) practice aids retrieval","Kumar, because massed practice keeps it fresh in STM",
   "Both the same, because total study time was equal","Kumar, because cramming encodes it more deeply"],0,
  "Distributed practice gives better retrieval than massed practice (cramming), even with the same total time.")
q(D,"scenario","After the general election, Encik Lim insists he 'knew all along' who would win, although he was unsure before voting. Which is this?",
  ["Hindsight bias","Flashbulb memory","Proactive interference","Encoding specificity"],0,
  "Hindsight bias: older memories are revised with new information, so you falsely believe you could have predicted the outcome.")
q(D,"roman","Which statements about Alzheimer's disease are correct?\nI. It is the most common type of dementia in the elderly.\nII. It begins mainly with anterograde amnesia.\nIII. Current drugs can reverse it.\nIV. High blood pressure is a risk factor.",
  ["I, II and IV only","I, II and III only","II, III and IV only","I, II, III and IV"],0,
  "Drugs can slow Alzheimer's but cannot stop or reverse it.")
q(D,"match","Which brain area is correctly matched to its memory role?",
  ["Amygdala: forming new emotional memories","Cerebellum: forming new episodic memories",
   "Hippocampus: storing motor skills and habits","Prefrontal cortex: storing procedural memory"],0,
  "Amygdala = new emotional memories; hippocampus = forming new semantic/episodic memories; cerebellum and motor cortex = procedural; prefrontal = STM.")
q(D,"evidence","Why can't most adults recall events from before about age three?",
  ["Explicit memory needs a more developed hippocampus and language","Infants' sensory memory lasts only a quarter of a second",
   "Early memories are erased by retroactive interference at birth","Infants have no long-term memory of any kind"],0,
  "Infantile amnesia: early memories may be implicit and hard to report; explicit memory develops with hippocampal changes and language.")
q(D,"assertion","Statement: Elaborative rehearsal leads to better long-term memory than rote repetition.\nReason: Making information meaningful adds retrieval cues and deeper processing.",
  AR,0,"Elaborative rehearsal links to the levels-of-processing model: meaning-based (deep) processing plus extra retrieval cues explains better recall.")
q(D,"definition","Repeated stimulation creates more, and more sensitive, receptor sites and synapses. What is this called?",
  ["Long-term potentiation","Maintenance rehearsal","Chunking","Sensory adaptation"],0,
  "Long-term potentiation is part of consolidation — the physical change in neurons when a memory forms.")

# ---------------- Learning 1 ----------------
D = "Learning 1"
q(D,"match","In Watson's Little Albert study, which label is correct?",
  ["Loud noise = UCS","White rat = UCS","Fear of the rat = UCR","Loud noise = CS"],0,
  "The loud noise naturally caused fear (UCS → UCR). The white rat was the NS that became the CS; fear of the rat is the CR.")
q(D,"roman","Which are principles for effective classical conditioning?\nI. The CS must come before the UCS.\nII. The CS and UCS should be close together in time.\nIII. The UCS should come several minutes before the CS.\nIV. The CS should be distinctive.",
  ["I, II and IV only","I, II and III only","II, III and IV only","I, II, III and IV"],0,
  "The CS should come just BEFORE the UCS (ideally a few seconds), be paired several times, and be distinctive.")
q(D,"scenario","A dog already salivates to a bell. A light is then repeatedly paired with the bell (no food). Soon the dog salivates to the light alone. What is this?",
  ["Higher-order conditioning","Stimulus generalisation","Spontaneous recovery","Vicarious conditioning"],0,
  "A strong CS (bell) is paired with a new neutral stimulus (light), which becomes a second CS.")
q(D,"scenario","A dog conditioned to a bell first salivates to the similar-sounding doorbell too, but the doorbell is never followed by food. Over time it salivates only to the bell. What has developed?",
  ["Stimulus discrimination","Stimulus generalisation","Extinction","Higher-order conditioning"],0,
  "Discrimination: the generalised response to a similar stimulus stops because that stimulus is never paired with the UCS.")
q(D,"scenario","Siew Lin, 5, watches her older sister scream at a cockroach. Without ever being hurt by one, Siew Lin now feels afraid whenever she sees a cockroach. Which process is this?",
  ["Vicarious conditioning","Higher-order conditioning","Latent learning","Stimulus discrimination"],0,
  "Vicarious conditioning: classical conditioning of an emotion by watching someone else's reaction.")
q(D,"data","Which schedule produces a 'scalloped' response pattern, with a pause after each reinforcement and faster responding as the next one becomes available?",
  ["Fixed interval","Variable interval","Fixed ratio","Variable ratio"],0,
  "Fixed interval gives a scalloped graph. Fixed ratio gives a stair-step graph; variable schedules give no pause.")
q(D,"match","Which schedule–example pairing is correct?",
  ["Variable ratio: a slot machine","Fixed interval: a 'buy 9, get 1 free' coffee card",
   "Fixed ratio: a monthly pay day","Variable interval: a 'buy 9, get 1 free' coffee card"],0,
  "Slot machine = variable ratio. Coffee loyalty card = fixed ratio. Pay day = fixed interval.")
q(D,"definition","Which of these is a SECONDARY reinforcer?",
  ["Merit points on a reward chart","A drink of water when thirsty",
   "Food pellets for a hungry rat","A warm hug for a crying baby"],0,
  "Secondary reinforcers become reinforcing by being paired with primary ones (praise, tokens, gold stars). Water, food and touch meet basic needs.")
q(D,"scenario","Arif's parents switch off his Wi-Fi for the night after he swears at his sister. Which consequence is this?",
  ["Negative punishment","Negative reinforcement","Positive punishment","Extinction"],0,
  "A pleasant stimulus (Wi-Fi) is REMOVED to make swearing less likely = negative punishment (punishment by removal).")
q(D,"scenario","To teach a dolphin to jump through a hoop, a trainer first rewards it for swimming near the hoop, then for touching it, then for passing through it. Which technique is this?",
  ["Shaping","Instinctive drift","Higher-order conditioning","Latent learning"],0,
  "Shaping reinforces successive approximations — small steps towards the goal behaviour.")
q(D,"scenario","Pigs trained to drop coins into a piggy bank start pushing the coins around with their snouts instead, even though this delays their food. What explains this?",
  ["Instinctive drift","Extinction","Spontaneous recovery","Stimulus generalisation"],0,
  "Instinctive drift: behaviour reverts to genetically controlled patterns (pigs root with their snouts), like raccoons dunking food.")
q(D,"roman","Which statements correctly compare operant and classical conditioning?\nI. Operant responses are voluntary (emitted).\nII. In classical conditioning, consequences after the response matter most.\nIII. In classical conditioning, the CS comes just before the UCS.",
  ["I and III only","I and II only","II and III only","I, II and III"],0,
  "Consequences matter in OPERANT conditioning. In classical conditioning, the antecedent stimuli (CS before UCS) matter.")
q(D,"scenario","A patient learns to lower her blood pressure by watching a screen that shows her readings as she relaxes. Which technique is this?",
  ["Biofeedback","Neurofeedback","Token economy","Applied behaviour analysis"],0,
  "Biofeedback brings involuntary bodily responses under voluntary control. Neurofeedback specifically gives feedback about brain activity (EEG, fMRI).")
q(D,"evidence","Thorndike's cat escapes the puzzle box faster on each trial, as the lever-pressing that opens the door becomes more frequent. Which principle does this support?",
  ["Law of effect","Insight learning","Latent learning","Classical conditioning"],0,
  "Responses followed by pleasurable consequences (escape, food) are repeated — the law of effect.")
q(D,"false","Which statement about learning is FALSE?",
  ["A toddler starting to walk is a clear example of learning","Learning is a relatively permanent change from experience",
   "Learning physically changes part of the brain","Spontaneous recovery suggests learning is relatively permanent"],0,
  "Walking is mainly maturation, not learning. Not all change is learning.")
q(D,"scenario","Students only ask their lecturer for deadline extensions when she is smiling, because that is when she usually says yes. What is her smile?",
  ["A discriminative stimulus","A conditioned emotional response","A negative reinforcer","A primary reinforcer"],0,
  "A discriminative stimulus is a cue that a response will be reinforced now.")

# ---------------- Learning 2 ----------------
D = "Learning 2"
q(D,"sequence","Which lists Bandura's four elements of observational learning in the correct order?",
  ["Attention → memory → imitation → motivation","Memory → attention → motivation → imitation",
   "Motivation → attention → imitation → memory","Attention → imitation → memory → motivation"],0,
  "The learner must first pay attention, then retain it, be able to reproduce it, and finally want to perform it.")
q(D,"data","In Tolman and Honzik's maze study, Group 3 was never rewarded and its errors stayed high throughout. What role does Group 3 play in the conclusion?",
  ["It shows that without a reward, learning isn't displayed","It proves the rats in Group 3 learned nothing at all",
   "It shows rewards slow down learning a maze","It shows insight is needed to learn a maze"],0,
  "Group 3 is a comparison: without reward, learning isn't shown. Group 2's sudden drop after Day 11 shows the learning had been hidden (latent), so Group 3 may also have learned without showing it.")
q(D,"definition","Bandura argued a behaviour can be learned without being performed until there is a reason to show it. What is this called?",
  ["Learning/performance distinction","Insight learning in apes","Learned helplessness","Thorndike's law of effect"],0,
  "The learning/performance distinction: children who saw the model punished still imitated once they were offered a reward.")
q(D,"match","Which researcher–concept pairing is correct?",
  ["Köhler: insight learning","Seligman: latent learning","Tolman: Bobo doll experiment","Bandura: learned helplessness"],0,
  "Köhler = insight (chimps and boxes); Tolman = latent learning (maze); Seligman = learned helplessness (dogs); Bandura = observational learning (Bobo doll).")
q(D,"roman","Which statements about Seligman's learned helplessness study are correct?\nI. Group A dogs had earlier received shocks they could not escape.\nII. Control dogs quickly jumped the hurdle to the safe side.\nIII. Group A dogs jumped to the safe side as soon as they heard the tone.",
  ["I and II only","I and III only","II and III only","I, II and III"],0,
  "Group A dogs stayed on the shock side and didn't try to escape — that is learned helplessness.")
q(D,"scenario","Mei Ling watched a YouTuber bake a fancy cake. She remembers the steps and has the skills, but she doesn't try it because the YouTuber's cake collapsed and viewers mocked it. Which element is missing?",
  ["Motivation","Attention","Memory (retention)","Imitation (motor reproduction)"],0,
  "Motivation is low when the model fails or is punished.")
q(D,"scenario","An advert for a new drink stars a famous singer in a bright, unusual costume. According to Bandura, which element of observational learning is this design aimed at?",
  ["Attention","Memory (retention)","Imitation (motor reproduction)","Learned helplessness"],0,
  "Distinctive features of a model help capture attention — the first element.")
q(D,"cross","Why is learned helplessness treated as cognitive learning rather than simple operant conditioning? (Learning 2 + Learning 1)",
  ["The dogs formed an expectation that their actions didn't matter","The dogs were reinforced each time they stayed still",
   "The dogs' fear was a reflex with no learning involved","The dogs simply became too tired to jump the hurdle"],0,
  "Cognitive theories study the mental events behind learning: the dogs learned an expectation that escape was impossible, so they stopped trying.")
q(D,"false","Which statement about insight is FALSE?",
  ["It is gained gradually through trial and error","It is the sudden perception of relationships in a problem",
   "It allows the solution to come quickly","Köhler described it in chimpanzees"],0,
  "Insight cannot be gained through trial-and-error learning alone; it is the sudden 'aha' moment.")
q(D,"assertion","Statement: Children who saw the model punished had still learned the aggressive actions.\nReason: When the experimenter later offered them a reward, they imitated the aggression.",
  AR,0,"Their later performance for a reward shows the learning had already happened — the learning/performance distinction.")
q(D,"scenario","Kumar rode to campus as a passenger every day for a term. The first time he drives himself, he takes the route perfectly without any mistakes. Which type of learning does this show?",
  ["Latent learning","Insight learning","Shaping","Learned helplessness"],0,
  "Learning that stays hidden until it becomes useful = latent learning, like Tolman's Group 2 rats.")
q(D,"roman","Which are cognitive learning theories covered in this chapter?\nI. Latent learning\nII. Insight learning\nIII. Learned helplessness\nIV. Conditioned taste aversion",
  ["I, II and III only","I, II and IV only","II, III and IV only","I, II, III and IV"],0,
  "Conditioned taste aversion is classical conditioning (Learning 1).")
q(D,"definition","Apart from learned helplessness, Martin Seligman is known for helping to develop which field?",
  ["Positive psychology","Classical conditioning","Gestalt psychology","Psychoanalysis"],0,
  "Seligman played a significant role in developing positive psychology.")
q(D,"predict","Based on the Bobo doll studies, what would you predict for children who often watch a cartoon hero being praised for hitting villains?",
  ["They will be more likely to imitate the hitting","They will avoid hitting, because they saw violence",
   "They won't learn the hitting unless they are rewarded","They won't notice the hitting at all"],0,
  "Children who saw an aggressive model rewarded imitated without prompting; a rewarded model raises motivation.")

# ---------------- Language & Thought ----------------
D = "Language & Thought"
q(D,"definition","What is the smallest unit of MEANING in a language?",
  ["Morpheme","Phoneme","Syntax","Pragmatics"],0,
  "Phonemes are the basic units of sound; morphemes are the smallest units of meaning ('playing' = play + ing).")
q(D,"match","Which pairing is correct?",
  ["Pragmatics: adjusting language to the social situation","Syntax: the meaning of words and sentences",
   "Semantics: rules for word order in a sentence","Phoneme: the smallest unit of meaning"],0,
  "Syntax = rules for combining words; semantics = rules for meaning; pragmatics = practical, social side (e.g. simpler language with children).")
q(D,"sequence","Which order of language development is correct?",
  ["Cooing → babbling → one-word speech → telegraphic speech → whole sentences",
   "Babbling → cooing → telegraphic speech → one-word speech → whole sentences",
   "Cooing → one-word speech → babbling → telegraphic speech → whole sentences",
   "Babbling → one-word speech → cooing → whole sentences → telegraphic speech"],0,
  "Cooing (~2 months), babbling (~6 months), one-word/holophrases (~1 year), telegraphic (~1.5 years), whole sentences (preschool).")
q(D,"scenario","Danial solves a quadratic equation using the quadratic formula, which always gives the answer if one exists. Which strategy is this?",
  ["Algorithm","Heuristic","Insight","Trial and error"],0,
  "An algorithm is a step-by-step procedure that always finds the correct solution if there is one.")
q(D,"scenario","To catch a 9 a.m. flight, Mei Ling starts from boarding time and plans each step backwards to decide when she must leave home. Which strategy is this?",
  ["Working backward","Subgoals","Algorithm","Mental set"],0,
  "Working backward starts from the goal and plans the route back to the starting point.")
q(D,"scenario","Faced with a 10,000-word thesis, Aina splits it into chapters and sets herself one chapter a week. Which strategy is this?",
  ["Subgoals","Working backward","Functional fixedness","Convergent thinking"],0,
  "Subgoals break a goal into smaller steps, each bringing the solution closer.")
q(D,"scenario","Encik Lim believes durian is unhealthy, so he reads only articles that agree and skips any that disagree. Which barrier is this?",
  ["Confirmation bias","Functional fixedness","Mental set","Availability heuristic"],0,
  "Confirmation bias: seeking evidence that fits our beliefs and ignoring evidence that doesn't.")
q(D,"scenario","Asked for an example of a 'bird', most Malaysian students say 'sparrow' rather than 'penguin'. What is the sparrow for them?",
  ["A prototype","A formal concept","A script","A morpheme"],0,
  "A prototype is the example that best matches a concept's defining characteristics, developed from experience.")
q(D,"definition","Which of these is a FORMAL concept?",
  ["A triangle: a closed shape with three straight sides","A 'good friend'",
   "A 'vehicle', which some people say includes a raft","'Comfort food'"],0,
  "Formal concepts are defined by strict rules or features. Natural concepts come from experience and are fuzzy.")
q(D,"definition","Which theorist argued that language comes first and then concepts develop?",
  ["Vygotsky","Piaget","Kosslyn","Köhler"],0,
  "Vygotsky: language first, then concepts. Piaget: concepts first, then language.")
q(D,"roman","Comparing mental imagery with perception, which statements are correct?\nI. Imagery is slower than perception.\nII. Imagery is top-down.\nIII. Imagery activates the visual cortex more strongly than perception does.",
  ["I and II only","I and III only","II and III only","I, II and III"],0,
  "Perception is faster, bottom-up and shows stronger visual cortex activity; imagery is slower, top-down and weaker.")
q(D,"scenario","A mother talks to her 6-month-old baby in a high-pitched, repetitive, sing-song voice. What is this called?",
  ["Child-directed speech","Telegraphic speech","Babbling","Holophrase"],0,
  "Child-directed speech is how adults and older children talk to infants; telegraphic speech and holophrases are produced by the child.")
q(D,"evidence","Kanzi the chimpanzee recognised about 150 words and followed some complex instructions. What does the lecture conclude about animal language?",
  ["There is no conclusive evidence animals can master syntax","Chimpanzees can use grammar exactly as humans do",
   "Animal communication is voluntary and symbolic like ours","Kanzi's case proves linguistic relativity is correct"],0,
  "Animal communication is mostly instinctive; there's no conclusive evidence that animals can master syntax.")
q(D,"false","Which statement about linguistic relativity is FALSE?",
  ["The Inuit 'many words for snow' claim strongly supports it","It is also known as the Sapir-Whorf hypothesis of language",
   "It says the language we speak controls thought and concepts","Overall, research findings on it are mixed and inconclusive"],0,
  "The Inuit snow claim turned out to be false, and the Dani findings support cognitive universalism.")
q(D,"assertion","Statement: Functional fixedness can stop people from solving problems.\nReason: People think of objects only in terms of their typical functions.",
  AR,0,"That's the definition of functional fixedness, and it explains why it blocks creative solutions.")
q(D,"cross","Puan Siti won't let her son take the bus after seeing several bus crash reports on the news, even though buses are statistically safe. Which concept best explains her judgement? (Language & Thought + Memory)",
  ["Availability heuristic: vivid examples come to mind easily","Representativeness heuristic: buses look like dangerous vehicles",
   "Functional fixedness: she sees buses only as transport","Algorithm: she followed a step-by-step safety rule"],0,
  "The availability heuristic judges likelihood by how easily examples come to mind; emotional news events are easy to retrieve.")
q(D,"evidence","How are problem-solving and decision-making related, according to the lecture?",
  ["Problem-solving is part of decision-making","Decision-making is part of problem-solving",
   "They are unrelated thinking processes","Decision-making only uses algorithms"],0,
  "Decision-making = identifying, evaluating and choosing alternatives; problem-solving is part of it.")

# ---------- build ----------
P = ROOT / "exam-mcq.json"
bank = [m for m in json.loads(P.read_text()) if not m["id"].startswith("xf-")]
for i, m in enumerate(Q, 1):
    assert len(m["opts"]) == 4 and 0 <= m["a"] < 4 and len(set(m["opts"])) == 4, m["q"][:50]
    bank.append({"id": f"xf-{i}", **m})
P.write_text(json.dumps(bank, ensure_ascii=False, indent=1))
from collections import Counter
print(len(Q), "new;", Counter(m["deck"] for m in Q))
