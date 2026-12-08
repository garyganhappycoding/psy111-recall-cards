# Aug 2023 past-year Section B article for Article practice: Williams & Bargh (2008), Science.
# Not openly licensed, so the site links to it and does not reproduce it; tasks are "choose"/"type" only.
import json, pathlib
I=[]
def t(key,label,prompt,accept,model,why=""):I.append({"key":key,"label":label,"tag":key.upper()[:4],"kind":"text","prompt":prompt,"accept":accept,"model":model,"why":why})
def ch(key,label,prompt,options,ans,model,why=""):I.append({"key":key,"label":label,"tag":key.upper()[:4],"kind":"choice","prompt":prompt,"options":options,"ans":ans,"model":model,"why":why})
t("cd","Conceptual definition","Conceptually define “interpersonal warmth”.",[["friend|help|trust"]],
 "A constellation of traits related to the perceived favourability of another person's intentions toward us, including friendliness, helpfulness and trustworthiness.","Introduction, citing Fiske et al. (2007).")
t("iv","Independent variable","What is the IV (in both studies)?",[["warm|temperat|hot|cold"]],"Physical temperature: warm vs cold (hot vs iced coffee in Study 1; hot vs cold therapeutic pad in Study 2).")
t("dv1","DV, Study 1","What was measured in Study 1?",[["warm|personality|trait|impression|rat"]],"Ratings of the target person ('Person A') on 10 personality traits, especially warmth-related traits.")
t("dv2","DV, Study 2","What was the DV in Study 2?",[["reward|gift|choice|chose|friend"]],"Choice of reward: a gift for a friend (prosocial) vs a reward for oneself.")
ch("tf","Theoretical framework","Which ideas form the theoretical framework? (pick the best)",["Attachment theory (Harlow, Bowlby) + concepts grounded in physical experience + the insula processing both kinds of warmth","Social capital theory","Cognitive dissonance theory","Social comparison theory"],
 "Attachment theory (Harlow, Bowlby) + concepts grounded in physical experience + the insula processing both kinds of warmth","Early physical warmth from caregivers links physical and psychological warmth; the insula processes both; priming works without awareness.")
t("harlow","Harlow's evidence","What did Harlow's monkey studies show, and why does it matter here?",[["cloth"],["wire|food|warm"]],
 "Infant monkeys preferred a warm cloth mother over a wire mother that provided food: contact comfort and warmth mattered beyond nourishment, linking physical warmth to attachment.")
t("insula","Brain region","Which brain region processes both physical temperature and interpersonal warmth/trust?",[["insula"]],"The insula (insular cortex).")
t("hyp","Overall hypothesis","State the overall hypothesis.",[["warm"],["interpersonal|feeling|trust|other"]],
 "Experiences of physical warmth (or coldness) would increase feelings of interpersonal warmth (or coldness), without the person's awareness of this influence.")
ch("design","Design","What design did both studies use?",["Between-subjects experiments","Cross-sectional surveys","Longitudinal correlational study","Case studies"],"Between-subjects experiments","Temperature was manipulated and each participant experienced only one condition.")
t("n1","Study 1 participants","How many took part in Study 1, and who were they?",[["41"]],"41 undergraduates, mostly white and female, mean age 18.5.")
t("proc1","Study 1 procedure","How was temperature manipulated in Study 1?",[["coffee|cup"]],
 "A confederate (blind to hypotheses) asked participants in the lift to hold her hot or iced coffee briefly while she wrote down their name.")
t("meas1","Study 1 measure","How was impression of the target measured?",[["asch|person a|10|trait|bipolar"]],
 "Asch's procedure: read about 'Person A' (intelligent, skilful, industrious, determined, practical, cautious), then rate them on 10 bipolar traits; half related to warmth, half unrelated.")
ch("res1","Study 1 result","What did Study 1 find?",["Hot-coffee participants rated the target as warmer, with no effect on unrelated traits","Iced-coffee participants rated the target as warmer","Coffee changed ratings on all traits equally (a halo effect)","No differences between conditions"],
 "Hot-coffee participants rated the target as warmer, with no effect on unrelated traits","M = 4.71 vs 4.25, F(1, 39) = 4.08, p = .05; unrelated traits F = 0.67, n.s.: specific to warmth, not mood/halo.")
t("n2","Study 2 participants","How many took part in Study 2?",[["53"]],"A separate group of 53 participants.")
t("proc2","Study 2 procedure","How was temperature manipulated in Study 2, and why was it changed?",[["pad|therapeutic|icy"]],
 "Participants held a hot or cold therapeutic (Icy Hot) pad as a 'product evaluation'. The experimenter was blind to condition, fixing Study 1's problem that the confederate knew the condition.")
ch("res2","Study 2 result","What did Study 2 find?",["Cold-pad participants mostly chose a reward for themselves (75%); warm-pad participants more often chose a gift for a friend (54%)","Warm-pad participants mostly chose a reward for themselves","Everyone chose the ice-cream certificate","Temperature had a main effect but framing did not matter"],
 "Cold-pad participants mostly chose a reward for themselves (75%); warm-pad participants more often chose a gift for a friend (54%)","Significant temperature × framing interaction (B = 2.85, p < .05); no main effects.")
ch("aware","Awareness","Were participants aware of the effect of the temperature?",["No: the effect happened without their awareness","Yes: they said the coffee made them kinder","Only in Study 2","The study did not consider awareness"],"No: the effect happened without their awareness","Participants showed no awareness of the impact on their judgements: a priming effect.")
t("lim","Critique","Name ONE limitation of these studies.",[["sample|small|41|53|undergrad|female|white|confederate|blind|p = 05|p 05|05|borderline|generali|lab|artificial|short"]],
 "Small, homogeneous student samples (41 and 53, mostly white, female); Study 1's confederate knew the condition; Study 1's p = .05 is borderline; brief lab manipulations may not generalise to real life.")
A={"id":"past-williams","v":1,"real":True,"lec":14,"level":2,"noText":True,"past":True,
 "title":"Experiencing Physical Warmth Promotes Interpersonal Warmth","short":"Past year 2023: Physical warmth promotes interpersonal warmth (Williams & Bargh, 2008)",
 "authors":"Williams, L. E.; Bargh, J. A.","year":2008,"journal":"Science","doi":"10.1126/science.1162548","url":"https://doi.org/10.1126/science.1162548",
 "license":"© AAAS (not openly licensed)","licNote":"Not openly licensed, so the article isn't reproduced here. Use the copy attached to the August 2023 past-year paper, or open it on Science (your HELP library login may be needed).",
 "design":"Two between-subjects experiments",
 "citation":"Williams, L. E., & Bargh, J. A. (2008). Experiencing physical warmth promotes interpersonal warmth. Science, 322(5901), 606–607. https://doi.org/10.1126/science.1162548",
 "source":"","text":[],"items":I}
p=pathlib.Path(__file__).resolve().parent.parent/"articles.json"
arts=[x for x in json.load(open(p)) if x["id"]!=A["id"]]
tr=[x for x in arts if x["id"]=="trial-trifiro"];rest=[x for x in arts if x["id"]!="trial-trifiro"]
json.dump(tr+[A]+rest,open(p,"w"),ensure_ascii=False,indent=1);print(len(I),"tasks;",len(arts)+1,"articles")
