# Trial-paper article (Trifiro & Prena, 2021) for Article practice.
# CC BY-NC-ND 4.0: the original PDF is shown unchanged, so tasks are "choose" / "type" only (no sentence picking from re-typed text).
import json, pathlib
I=[]
def t(key,label,prompt,accept,model,why=""):I.append({"key":key,"label":label,"tag":key.upper()[:4],"kind":"text","prompt":prompt,"accept":accept,"model":model,"why":why})
def ch(key,label,prompt,options,ans,model,why=""):I.append({"key":key,"label":label,"tag":key.upper()[:4],"kind":"choice","prompt":prompt,"options":options,"ans":ans,"model":model,"why":why})
ch("design","General method","What is the research design?",["Cross-sectional survey (correlational) with mediation analysis","Randomised experiment","Longitudinal study with three waves","Meta-analysis"],"Cross-sectional survey (correlational) with mediation analysis",
 "A one-time online survey of undergraduates, analysed with Hayes' PROCESS mediation models. Nothing was manipulated.","Look at the Method and Data Analysis sections: questionnaires at one time point, no groups assigned.")
t("cd","Conceptual definition (active use)","Conceptually define ACTIVE SNS use.",[["connect|engag|interact|upload|lik|comment|post"]],
 "Using SNS to connect and engage with others (e.g. uploading pictures, liking or commenting on posts), rather than passively monitoring others' lives.","Introduction: active use is contrasted with passive use (monitoring without engaging).")
t("cd2","Conceptual definition (intensity)","How do the authors conceptually define INTENSITY of use?",[["emotional|emotionally"],["connect|attach|tie"]],
 "The strength of a user's emotional connection to SNS content / the platform.","Stated in the section on Active SNS Usage, Intensity of Use, and Social Capital.")
t("iv","Predictor (IV)","What is the predictor variable?",[["active"]],"Active Instagram use.")
t("med","Mediator","What is the mediating variable?",[["intens|emotional connection"]],"Intensity of Instagram use.","A mediator explains HOW the predictor relates to the outcome: active use → more intense use → better outcomes.")
t("dv","Outcome variables (DVs)","What are the TWO outcome variables?",[["self esteem|selfesteem"],["well|life satisfaction"]],"Self-esteem and (subjective) well-being.")
ch("tf","Theoretical framework","Which theory forms the theoretical framework?",["Social capital theory","Social comparison theory","Self-determination theory","Uses and gratifications theory"],"Social capital theory",
 "Social capital theory: relationships and networks give benefits such as belonging and connectedness.","Social comparison is mentioned only as background on passive use.")
t("tfm","Mechanism","In your own words, explain WHY active, intense use should raise self-esteem and well-being.",[["social capital|connect|belong|community"]],
 "Active and intense use generates social capital: users feel more connected to and part of their online community, which raises self-esteem and well-being.")
t("h1","Hypothesis 1","State Hypothesis 1.",[["active"],["self esteem|selfesteem"],["intens|mediat"]],
 "Higher levels of active Instagram use will be associated with increased self-esteem, with intensity as a mediating variable.")
t("h2","Hypothesis 2","State Hypothesis 2.",[["active"],["well"],["intens|mediat"]],
 "Higher levels of active Instagram use will be associated with increased well-being, with intensity as a mediating variable.")
t("sample","Sample","How many usable responses were analysed, and who were they?",[["359"]],
 "359 usable responses (of 411 submitted) from US undergraduate college students; 34% male, 65.7% female, mean age 20.06.")
ch("sampling","Sampling method","How were participants recruited?",["Snowball/convenience sampling via Facebook and Instagram posts, plus extra credit at one university","Simple random sampling from a national register","Stratified random sampling of US colleges","Cluster sampling of classrooms"],
 "Snowball/convenience sampling via Facebook and Instagram posts, plus extra credit at one university","Recruited through social media posts and extra credit; the abstract calls it a snowball sample. Not random, so generalisability is limited.")
t("od","Operational definition (self-esteem)","How was SELF-ESTEEM measured?",[["rosenberg"]],"The Rosenberg Self-Esteem Scale: 10 statements on a 5-point Likert scale (α = .89).")
t("od2","Operational definition (well-being)","How was WELL-BEING measured?",[["satisfaction with life|swls|life satisfaction"]],"The Satisfaction With Life Scale: 5 Likert items (α = .86).")
ch("rel","Reliability","Which measure had the LOWEST internal consistency (Cronbach's α)?",["Active use (α = .73)","Intensity (α = .83)","Self-esteem (α = .89)","Well-being (α = .86)"],"Active use (α = .73)","All are acceptable (≥ .70), but the adapted active-use measure is the weakest.")
ch("res","Hypothesis 1 result","What did the mediation analysis show for Hypothesis 1?",["Supported: the indirect effect through intensity was significant, and the direct effect was not","Not supported: active use was unrelated to self-esteem","Supported, but intensity was not a mediator","Only partly supported because p > .05"],
 "Supported: the indirect effect through intensity was significant, and the direct effect was not","ab = 0.11, 95% CI [0.0004, 0.22], did not include zero; direct effect c' = 0.08, p = .401.")
ch("eff","Effect size","How strong was the correlation between active use and self-esteem (r = .13)?",["Weak","Moderate","Strong","Perfect"],"Weak","The authors themselves call it 'weak' and 'slight'.")
ch("causal","Causal claims","Can the study conclude that active Instagram use CAUSES higher self-esteem?",["No: the cross-sectional survey can only show associations","Yes: mediation analysis proves causation","Yes: the sample was large enough","Yes: all hypotheses were supported"],
 "No: the cross-sectional survey can only show associations","The authors admit it is 'impossible to assert causality', yet the abstract says usage patterns 'impact' outcomes, which overclaims.")
ch("err","Reporting error","Which reporting error can you spot in the Method?",["The Rosenberg Self-Esteem Scale is cited as Diener et al. (1985), the Satisfaction With Life Scale paper","The sample size is never reported","No hypotheses are stated","The DOI is missing"],
 "The Rosenberg Self-Esteem Scale is cited as Diener et al. (1985), the Satisfaction With Life Scale paper","Correct source: Rosenberg, M. (1965). Society and the adolescent self-image. Princeton University Press. The authors also say the SWLS measures affect AND life satisfaction, but it only measures life satisfaction.")
t("lim","Limitation","Name ONE limitation the authors acknowledge.",[["caus|cross sectional|effect size|weak|small|mutually exclusive|passive|survey"]],
 "Causality can't be asserted; weak effect sizes; active and passive use are not mutually exclusive categories; survey research has flaws.")
t("fut","Future research","Suggest ONE direction for future research the authors give.",[["passive|experiment|interview|observ|measure|other variable"]],
 "Study passive use and lack of intensity; use experiments, interviews or behavioural observation; develop a measure of frequency and intensity of usage patterns; examine other variables affecting outcomes.")
A={"id":"trial-trifiro","v":1,"real":True,"lec":14,"level":2,"noText":True,"pdf":"papers/trifiro-prena-2021.pdf",
 "title":"Active Instagram Use and Its Association With Self-Esteem and Well-Being","short":"Trial paper: Active Instagram use and self-esteem (Trifiro & Prena, 2021)",
 "authors":"Trifiro, B. M.; Prena, K.","year":2021,"journal":"Technology, Mind, and Behavior","doi":"10.1037/tmb0000043","url":"https://doi.org/10.1037/tmb0000043",
 "license":"CC BY-NC-ND 4.0","licNote":"Licensed CC BY-NC-ND 4.0 (creativecommons.org/licenses/by-nc-nd/4.0). The original PDF is shown unchanged for non-commercial study.",
 "design":"Cross-sectional survey (mediation analysis)",
 "citation":"Trifiro, B. M., & Prena, K. (2021). Active Instagram use and its association with self-esteem and well-being. Technology, Mind, and Behavior, 2(3), 266–270. https://doi.org/10.1037/tmb0000043",
 "source":"","text":[],"items":I}
p=pathlib.Path(__file__).resolve().parent.parent/"articles.json"
arts=[x for x in json.load(open(p)) if x["id"]!=A["id"]]
json.dump([A]+arts,open(p,"w"),ensure_ascii=False,indent=1);print(len(I),"tasks; articles:",len(arts)+1)
