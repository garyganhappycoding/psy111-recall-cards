# Concept cards for every point in the Lecture 14 "Specific Topic Tips" (exam workshop),
# with answers taken from the matching lecture slides (src points to those slides).
import json, pathlib
D="L14 · Final exam topic tips"
S1="1 · Research as a conversation (L1–2)";S2="2 · Scientific reports (L2–3)";S3="3 · Academic writing (L4–5)"
S4="4 · Literature review (L6–7)";S5="5 · Integrity & APA (L8)";S6="6 · Logic & arguments (L10–12)";S7="7 · Critiquing research (L14)"
C=[]
def c(sec,name,q,clues,ans,lec,p):
    C.append({"id":f"t14-{len(C)+1}","deck":D,"sec":sec,"name":name,"q":q,"clues":clues,"ans":"\n".join(ans),"src":{"lec":lec,"p":p},"sim":[]})

c(S1,"Research as a conversation","What does it mean that research is a scientific conversation, and how do you add to it?",
  ["Think of a reply that builds on a claim","Where does the conversation happen?"],
  ["An exchange of thoughts, information and arguments in which each person adds something new AND relevant","Happens when researchers publish work in scientific journals and others respond to it","You join by reading recent research, critiquing weak arguments or findings, and building on/extending findings"],1,[18,19])
c(S1,"Good vs irrelevant questions to a researcher","When talking to a researcher about their findings, what kind of question adds to the conversation, and what is less relevant?",
  ["Builds on what she studies","Not personal or untestable"],
  ["Adds to it: questions that build on the claim, e.g. the mechanism behind a finding, the design or measures used, other variables or groups","Less relevant: personal questions, moral judgements, untestable claims (e.g. asking about the secret organisations themselves) or topics far from her research focus","E.g. a conspiracy-belief researcher would welcome questions about the cognitive biases behind such beliefs"],1,[20,21])
c(S1,"Academic vs non-academic writing","How is scientific/academic writing different from other forms of writing?",
  ["Who writes it and for whom","Is it checked?"],
  ["Academic writing is critical, informed, intellectual and objective: the formal, logical expression of research","It relies on evidence and citations, is precise and succinct, and is usually peer-reviewed","Not academic: blogs, newspaper/magazine articles, Wikipedia, social media, opinion pieces"],4,[2,4])
c(S1,"Causation vs correlation","What is the difference between a causal relationship and a correlation (relationship)?",
  ["Which design allows each one?","Words to use"],
  ["Causal: a change in one variable causes the change in another; only experiments (manipulation + random assignment) can show this","Correlation/non-causal: the variables are related but one cannot be said to cause the other","Correlational language: 'related to', 'associated with', 'positive/negative relationship'"],1,[22])
c(S1,"Research question vs hypothesis","What is a research question, and how is a hypothesis different?",
  ["One is a question, one is a prediction","Both must be testable"],
  ["Research question: asks about a specific relationship between variables (e.g. Are right-handers more creative than left-handers?)","Hypothesis: a prediction about the expected relationship between the variables, based on logical and relevant evidence","Both must be testable (measurable)"],1,[22,24,25])
c(S1,"Extracting the variables","How do you identify the variables in a study?",
  ["Something that changes","Predictor vs outcome"],
  ["A variable is any measurable phenomenon that can change in degree, amount or intensity","Look for what is manipulated or used to predict (IV/predictor) and what is measured as the result (DV/outcome)","E.g. 'Plants in the office increased mood, productivity and engagement': plants = IV; mood, productivity, engagement = three outcome variables"],2,[29])
c(S1,"What makes a research question new","What makes a research question new?",
  ["Fills a gap","Not just 'never done'"],
  ["It addresses a research gap: something not yet studied that SHOULD be studied","E.g. a new population or context, new variables, or a new/better method or design","It should contribute meaningfully to knowledge, not just be unusual"],2,[19,23])
c(S1,"The scientific method","What is the scientific method, and what is the sequence of steps?",
  ["Starts with a question","Ends with conclusions"],
  ["A set of principles and procedures for observing, testing and falsifying claims","1 Ask a question → 2 Do background research → 3 Construct hypotheses → 4 Test with an experiment/collect data → 5 Analyse data and draw conclusions → 6 Report/communicate results"],1,[15,17])
c(S1,"Testable (measurable)","Why must research questions and hypotheses be testable, and what is a non-scientific question?",
  ["Can data answer it?","Example of untestable"],
  ["Scientific questions can be answered by collecting data with the scientific method (e.g. Does sleep deprivation affect cognitive performance?)","Non-scientific questions can't be tested: moral, philosophical or supernatural ones (e.g. What is the meaning of life? Is life a dream?)"],1,[15,16])

c(S2,"Types of journal articles","What are the main types of journal articles?",
  ["Four types","One has two kinds of review"],
  ["Empirical: new (primary) data analysed to test hypotheses","Theoretical/conceptual: a model or theory built from existing findings; no new data","Review: summarises a field; a systematic review (systematic search, inclusion criteria) or a meta-analysis ('study of studies' that statistically combines effect sizes)","Conference proceedings: papers accepted at a conference (empirical, theoretical or review)"],2,[8])
c(S2,"Systematic review vs meta-analysis","How does a systematic review differ from a meta-analysis?",
  ["Both search systematically","Statistics"],
  ["Systematic review: systematic search with inclusion/exclusion criteria, findings summarised in words","Meta-analysis: also systematic, but statistically combines results of many studies into an overall effect size (e.g. weighted r)","Key word: 'study of studies' with pooled statistics = meta-analysis"],2,[8])
c(S2,"Peer review","What is peer review, and what are its stages?",
  ["Experts","Editor first"],
  ["Review of a manuscript by other experts in the field before it can be published: quality control for rigour and validity","Stages: submission → editor screens fit/basic criteria → reviewers evaluate → reject, revise-and-resubmit, or accept","Reviewers judge the value/novelty, methods, consistency of results, arguments, language"],2,[9,11,12])
c(S2,"Peer-reviewed or not? Credibility","When is writing considered peer-reviewed and credible, and what is grey literature?",
  ["Professional gate-keeping","White papers"],
  ["Peer-reviewed: published in a scientific journal after review by subject-matter experts","Not scientific literature: blogs, news and magazine articles, Wikipedia, interviews, forwarded messages, even if written by experts","White/policy papers and organisational reports are grey literature: may contain research but are not peer-reviewed"],2,[13,14])
c(S2,"Structure of a scientific report","What do you expect to find in each section of an empirical article?",
  ["Abstract to Discussion","Where does the TF go?"],
  ["Abstract: brief summary of the whole study","Introduction/literature review: background, definitions, past research, theoretical framework, research gap, RQ and hypotheses","Method: design, participants, measures, procedure","Results: statistics testing the hypotheses","Discussion: summary of findings (no statistics), links to literature, implications, limitations, future research"],2,[18,19,20,21])
c(S2,"Operational vs conceptual definitions","What is the difference between a conceptual and an operational definition?",
  ["Meaning vs measurement","Creativity example"],
  ["Conceptual: what the variable means (its characteristics), e.g. creativity = the production of novel, useful products","Operational: how the variable is measured, e.g. creativity = total score on the Torrance Tests of Creative Thinking","Memory hook: operational = measurement, conceptual = explanation"],2,[24])
c(S2,"Theoretical framework","What is a theoretical framework?",
  ["How and why","Where is it?"],
  ["An evidence-based explanation of HOW and WHY the variables are connected","It justifies and informs the hypotheses; found in the introduction/literature review","Not always labelled 'framework'; may need to be inferred"],3,[3,5])
c(S2,"Strong vs weak theoretical framework","What makes a theoretical framework strong or weak?",
  ["Listing findings ≠ framework","Three ways to present one"],
  ["Strong: explains the mechanism linking the variables and is supported by existing findings","Weak: merely lists consistent findings ('A is related to B') without explaining why","Can be a formally named model (e.g. General Aggression Model), a theory/concept (e.g. availability heuristic) or an explanatory mechanism (e.g. social comparison)"],3,[5,7])
c(S2,"p-values (p < .05 vs p > .05)","What does a p-value below or above .05 mean?",
  ["Significant or not","Marginal?"],
  ["p < .05: statistically significant; the effect is unlikely to be due to chance (reject the null)","p > .05: not significant; no reliable evidence of an effect (it doesn't prove there is no effect)","'Marginally significant' results (e.g. p = .08) are still not significant"],3,[15,18])
c(S2,"Reliability vs validity","What is the difference between reliability and validity?",
  ["Consistency","Accuracy"],
  ["Reliability: the measure gives consistent scores (e.g. across time or items, Cronbach's α)","Validity: the measure/procedure accurately measures what it claims to (appropriate for the research question)","A measure can be reliable but not valid"],5,[6])

c(S3,"Lexical density","What is lexical density?",
  ["Compactness","Formula"],
  ["The compactness of language: how much information is packed into few words","Formula: content words (nouns, verbs, adjectives, adverbs) ÷ total words × 100","Academic writing aims for moderate–high density, as long as specialist terms are defined"],4,[9,10])
c(S3,"Nominalisation","What is nominalisation?",
  ["Verbs → nouns","Example"],
  ["Greater use of nouns than verbs: turning actions into concepts","E.g. 'being unfaithful to your spouse' → 'infidelity'; 'getting involved in promiscuous behaviour' → 'promiscuity'","Creates a more concise, confident tone"],4,[17,18])
c(S3,"Impersonal construction","What is impersonal construction?",
  ["Distance and objectivity","Pronouns"],
  ["Backgrounding the researcher and participants (passive or third-person voice) to create distance and objectivity","E.g. 'The data were analysed…' instead of 'I analysed…'","Limit personal pronouns; acceptable only if they improve clarity"],4,[21,22])
c(S3,"Hedging","What is hedging, and which words should you avoid?",
  ["Tentativeness and caution","Certainty words"],
  ["Cautious language showing the tentativeness of claims: suggest, may, likely, appears to","Shows the writer is open to revising conclusions","Avoid certainty words: prove, must, fact, definitely, always"],4,[25,26])
c(S3,"Telegraphing and weasel words","What are telegraphing and weasel words?",
  ["Announcing","Vague sources"],
  ["Telegraphing: announcing what the text will do instead of doing it ('This review will show…'): show, don't tell","Weasel words: vague, misleading claims ('Many people believe…', 'Researchers generally believe…') with no specific citation"],4,[14])
c(S3,"Drafting process","What is the drafting process?",
  ["Starts with free writing","Ends with polishing"],
  ["Free writing → outlining → drafting → editing → polishing (the slides list 6 steps: free writing, outline, first draft, redrafting/revising, editing, polishing)","Editing: sentence/paragraph changes to content and wording","Polishing: formatting, spelling, punctuation, final proofread"],5,[9,12,13])
c(S3,"Professional correspondence","How should you phrase messages or requests to professionals?",
  ["Formality, culture, tone, goals","Structure of the email"],
  ["Consider formality, culture, tone and goals; stay formal until told otherwise","Use the correct title and salutation (Dear Dr./Prof. …), introduce yourself (name, university, department, country if overseas)","State the purpose concisely (75–100 words), clear subject line, formal sign-off (Yours sincerely / Best regards) with contact details","Leave out irrelevant details, e.g. your student ID when writing to another university"],5,[26,30,35,36,37])

c(S4,"Characteristics of a good literature review","What are the characteristics of a good literature review?",
  ["Definitions","Logical connections","Argument"],
  ["Clear conceptual definitions of the terms/variables","Logical connections between variables (a strong theoretical framework)","Relevant past evidence supporting each claim","An argument for why the proposed research area is important (research gap)"],6,[7])
c(S4,"Process of a literature review","What is the process of writing a literature review?",
  ["Five stages","Not always linear"],
  ["1 Search (define scope) → 2 Quick read → 3 Assess relevance → 4 Critical reading → 5 Extraction and organisation","The process need not be linear: new articles may make you go back and revise your question"],6,[8,30])
c(S4,"Keywords","Why are keywords important?",
  ["Searching","Deciding quickly"],
  ["Commonly used terms for frequently studied variables, usually placed after the abstract","They help you search databases and narrow your search quickly","They help you judge quickly whether an article fits your topic"],6,[12,14])
c(S4,"Assessing relevance","What do you consider when deciding which articles to cite and which to set aside?",
  ["Same variables?","Closely vs broadly related"],
  ["Are the variables defined similarly (conceptually and operationally)?","Does it include at least two relevant or closely related variables?","Is it the right population/context?","Cite closely related studies; set aside broadly related or unrelated ones (e.g. blue light and sleep is too distant for a review on chronotype and cognition)"],6,[20,21,22])
c(S4,"Author- vs concept-centric","What is the difference between author-centric and concept-centric organisation of articles?",
  ["Study by study","By theme"],
  ["Author-centric: organised study by study (what each author found); deep but can read like a list","Concept-centric: organised by themes/general findings across several studies; better for synthesis and argument"],6,[27,29])
c(S4,"Research gap","What is a research gap, and what makes a strong one?",
  ["Not yet addressed, but should be","Strong vs weak"],
  ["An area not yet addressed but that SHOULD be, derived after reviewing the literature","Strong: novel and important; filling it meaningfully improves knowledge (may help build a new framework)","Weak: just 'never been done', or naming limitations of past studies and doing nothing about them"],7,[24,25,27])
c(S4,"Theoretical vs practical implications","How does a theoretical implication differ from a practical implication?",
  ["The so-what","For whom?"],
  ["Theoretical: the 'so-what' for researchers and theory: supports, refines or extends a theory/model","Practical: the 'so-what' for the real world: what practitioners, policy-makers or society can do with the findings","Not implications: limitations or suggestions for future research"],7,[29,31])
c(S4,"Broad-narrow-broad","What is the broad-narrow-broad approach?",
  ["Opening, middle, end"],
  ["Broad opening: introduce the topic, define key terms, give context and importance","Narrow middle: the specific research gap, RQ, hypotheses (and method/results in a paper)","Broad ending: the wider implications and significance"],7,[5,6])

c(S5,"Paraphrasing and plagiarism","What is paraphrasing, what is plagiarism, and why is paraphrasing important?",
  ["Own words AND structure","Credit"],
  ["Paraphrasing: expressing another's ideas in your own words and sentence structure, still with a citation","Plagiarism: using another's words or ideas without due credit (e.g. 3+ words in a row uncited; only swapping synonyms); can be accidental","Paraphrasing shows comprehension and acknowledgement and avoids plagiarism (RAP: Read, Ask, Put)"],8,[4,5,11,12])
c(S5,"Primary vs secondary citation","What is the difference between a primary and a secondary citation, and how do you format it?",
  ["As cited in","Reference list"],
  ["Primary: citing the source you read first-hand","Secondary: citing a work described in another source, e.g. (Henderlong & Lepper, 2002, as cited in Brummelman et al., 2004)","Only the source you actually read goes in the reference list"],8,[32,33,34])
c(S5,"In-text citation formats","How do you cite direct quotes, 2 authors, 3+ authors and the same author in the same year?",
  ["Page number","et al.","a, b"],
  ["Direct quote: quotation marks + author, year, page, e.g. (Ng, 2017, p. 57)","Two authors: always both, e.g. (Christian & Griffiths, 2016) / Christian and Griffiths (2016)","Three or more: first author + et al. from the first citation","Same author, same year: add a, b, e.g. Fredrickson (2013a, 2013b)"],8,[29,30,31,37,38])
c(S5,"Reference list formats","What are the APA 7 reference formats for a journal article, book, book chapter and conference proceedings?",
  ["Italics: journal + volume","In … (Ed.)"],
  ["Journal: Author, A. A. (Year). Title of article. Journal Name, Volume(Issue), pages. https://doi.org/… (journal name and volume in italics)","Book: Author, A. A. (Year). Title of book (italics, sentence case). Publisher.","Chapter: Author, A. A. (Year). Title of chapter. In B. Editor (Ed.), Title of book (pp. x–y). Publisher.","Conference proceedings: published in a journal → journal format; in an edited book → chapter format"],8,[46,47,51,52])

c(S6,"Arguments and why we have them","What is an argument, and why do we argue?",
  ["Reasons for a claim","Three purposes"],
  ["A statement giving reasons to believe a claim: what is true and why (not a fight)","We argue to persuade, to convince/explain, or to reach a compromise","Not an argument: refusing to change your mind, or simply stating a preference (e.g. ordering food)"],10,[5,6])
c(S6,"Propositions","What is a proposition, and what two requirements must it meet?",
  ["True or false","Role in the argument"],
  ["A sentence that can be either true or false","Within an argument it is either a premise or a conclusion","Questions, commands and exclamations are not propositions"],10,[8,9])
c(S6,"Standard form","What is the standard form of an argument?",
  ["Premises above the line"],
  ["Premise 1, Premise 2 (add as needed), a line, then the Conclusion","Shows clearly how the premises support the conclusion"],10,[10,11])
c(S6,"Deductive: validity and soundness","What are validity and soundness in deductive arguments?",
  ["Structure vs truth","Can it be sound but invalid?"],
  ["Deductive arguments aim for a guaranteed (logically certain) conclusion","Valid: impossible for all premises to be true and the conclusion false (structure)","Sound: valid AND all premises are true","Arguments can be valid but unsound, but never sound but invalid; affirming the consequent is invalid"],10,[16,17,24,25,29])
c(S6,"Inductive arguments","What are the features of inductive arguments?",
  ["Invalid, defeasible, vary in strength","Context and stakes"],
  ["Reason to a probable conclusion; judged by strength, not validity (all are technically invalid)","Defeasible: open to revision; adding premises can strengthen or weaken them","How important an argument is depends on its context and stakes"],11,[5,7,12])
c(S6,"Generalising","How can inductive generalisations be made stronger?",
  ["Three criteria"],
  ["Logic/structural soundness: premises are true, justified and relevant","A large sample size","Objectivity: an unbiased sample and an unbiased research question/data collection"],11,[16,18])
c(S6,"Falsifiability","What is falsifiability, and why is it important for scientific progress?",
  ["Can it be proven wrong?","Popper"],
  ["A claim is falsifiable if some observation could prove it wrong","Science progresses by eliminating flawed ideas through attempts to falsify them; what survives is closer to the truth","Unfalsifiable claims (e.g. an invisible, undetectable dragon) are not reasonable to accept"],11,[21,23,24])
c(S6,"Logical fallacies (list)","Name the logical fallacies on the exam list, with one line each.",
  ["8 types","Relevance has sub-types"],
  ["Slippery slope: allowing x will lead to disaster","False dichotomy: only two options are presented","Ambiguity: a word or phrase with more than one meaning","Fallacies of relevance: ad hominem, appeal to authority, appeal to popular assent (also emotion, tradition)","Circular: the conclusion is in the premises","Straw man: misrepresents the opponent's argument","Red herring: changes the subject","False equivalence: treats two different things as the same"],12,[5,6,7,8,11,19,20,21,22])

c(S7,"Critiquing scientific research","Why should published articles still be critiqued?",
  ["Published ≠ perfect"],
  ["Even 'scientific' articles vary in quality; publication doesn't mean the work is perfect","Use what you learned: article components, academic writing and argumentative logic","The more articles you read, the better you can judge quality and merit"],14,[11,15])
c(S7,"Guiding questions for a critique","What are the guiding questions for critiquing an article?",
  ["Seven questions","Then suggest improvements"],
  ["Are concepts and terms accurately defined?","Does the author reference relevant, informative research?","Does the author critique past research and identify an interesting gap?","Is the theoretical framework logically connected to the RQ, aim and hypotheses?","Is there enough detail in the method to know how the study was done?","Are the results sufficiently detailed?","Does the discussion give the theoretical and practical significance? Then suggest 1–2 improvements"],14,[14])

out=pathlib.Path(__file__).resolve().parent.parent/"cards.json"
cards=json.load(open(out))
cards=[x for x in cards if x["deck"]!=D]+C
json.dump(cards,open(out,"w"),ensure_ascii=False,indent=1)
print(len(C),"L14 cards; total",len(cards))
