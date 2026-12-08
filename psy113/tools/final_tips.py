# PSY113 final-exam questions written from the Lecture 14 "Specific Topic Tips",
# modelled on the Aug 2023 past paper and the Aug 2026 practice questions.
import json, pathlib
Q=[]
def q(tip,lec,style,qtext,opts,a,why,fixed=False,set_=None):
    d={"id":f"fx-{len(Q)+1}","lec":lec,"style":"F"+str(tip),"styleName":style,"tip":tip,"q":qtext,"opts":opts,"a":a,"why":why}
    if fixed:d["fixed"]=True
    if set_:d["set"]=set_
    Q.append(d)

# ---------- T1: Intro & research as a scientific conversation (L1-2) ----------
q(1,1,"Join the conversation","At a conference, a researcher tells you she has run several studies showing that students who multitask during lectures remember less. Which question would BEST add to this scientific conversation?",
 ["“Did the effect hold when you compared studies that used different designs, such as experiments and surveys?”","“Do you think multitasking is morally wrong for students?”","“Which phone brand do your participants mostly use?”","“Have you ever multitasked in a lecture yourself?”"],0,
 "A good conversational question builds on how the evidence was produced (design, measures, samples). Moral judgements, irrelevant details and personal questions don't add to the research conversation.")
q(1,1,"Join the conversation","A psychologist studying loneliness in older adults explains that lonely seniors visit doctors more often. She would MOST likely be keen to continue the conversation if you asked about…",
 ["…the mechanisms that might explain why loneliness leads to more doctor visits.","…which hospitals in the city have the shortest queues.","…whether loneliness is caused by bad luck.","…how much doctors are paid for each visit."],0,
 "Asking about the explanation (mechanism) behind her finding extends her research. The other questions are unrelated or untestable.")
q(1,1,"Causation vs correlation","A survey finds that students who drink more coffee report higher stress. Which conclusion is MOST appropriate?",
 ["Coffee intake and stress are positively related, but the survey cannot show that coffee causes stress.","Drinking coffee causes students to feel stressed.","Stress causes students to drink more coffee.","Coffee and stress are unrelated because surveys are unreliable."],0,
 "A correlational survey shows a relationship (association), not causation. Either direction, or a third variable such as exam pressure, could explain it.")
q(1,1,"Causation vs correlation","Which study design would allow a researcher to conclude that background music CAUSES better concentration?",
 ["Randomly assigning students to study with or without music and then comparing their concentration scores","Asking students how often they listen to music and how well they concentrate","Observing students in a library and noting who wears headphones","Interviewing students about their favourite study music"],0,
 "Only an experiment with manipulation and random assignment can support a causal claim. The other designs are correlational or descriptive.")
q(1,1,"Hypothesis vs research question","Which of the following is a HYPOTHESIS rather than a research question?",
 ["Students who sleep at least seven hours will score higher on a memory test than those who sleep less.","Is sleep duration related to memory performance in students?","What is the relationship between sleep and memory?","How does sleep affect learning?"],0,
 "A hypothesis is a testable prediction about the expected relationship (including its direction). The others are questions.")
q(1,1,"Identify the variables","“Employees who received weekly praise from supervisors reported higher job satisfaction and took fewer sick days than employees who received no praise.” Which statement about the variables is correct?",
 ["Praise (weekly vs none) is the independent variable; job satisfaction and sick days are two outcome variables.","Job satisfaction is the independent variable; praise is the outcome.","There is only one variable: praise.","Sick days is the independent variable; job satisfaction is the outcome."],0,
 "The condition that differs between groups (praise) is the predictor/IV. Job satisfaction and sick days are both measured outcomes (DVs).")
q(1,1,"Testable research questions","Which research question is MOST suitable for empirical research?",
 ["Do adolescents who use social media for more than three hours a day report lower self-esteem?","Is social media the work of the devil?","What is the true purpose of human existence online?","Will people in the year 3000 still use social media?"],0,
 "Empirical questions must be testable with measurable variables. Supernatural, philosophical and unobservable-future questions can't be tested.")
q(1,1,"Scientific method order","Which sequence BEST describes the scientific method?",
 ["Ask a question → review literature → form a hypothesis → collect data → analyse data → draw conclusions and share them","Form a conclusion → collect data → ask a question → publish","Collect data → form a hypothesis to fit it → publish","Review literature → publish → collect data → ask a question"],0,
 "The scientific method moves from a question, through existing knowledge and a testable hypothesis, to data collection, analysis and sharing conclusions.",fixed=True)
q(1,1,"What makes a question new","A student wants her research question to be NEW. Which change would BEST achieve this?",
 ["Testing a well-known relationship in a population or context where it has never been examined","Repeating the most-cited study in the area exactly as it was done","Choosing the topic she personally enjoys most","Using more complicated vocabulary in the research question"],0,
 "A question is new when it addresses something not yet known, such as a new population, context, variable or method. Personal interest or fancy wording doesn't make it new.")
q(1,1,"Is it academic writing?","Which of the following counts as academic (scholarly) writing?",
 ["A peer-reviewed journal article reporting a survey of 400 nurses' burnout levels","A popular magazine column giving tips on avoiding burnout","A nurse's personal blog about her worst shift","A hospital's Instagram post celebrating Nurses' Day"],0,
 "Academic writing is objective, evidence-based and written for a scholarly audience; peer review adds gate-keeping. Columns, blogs and social media posts are not scholarly.")

# ---------- T2: Understanding & evaluating scientific reports (L2-3) ----------
q(2,2,"Name the paper type","Researchers collect data from 60 studies on mindfulness and anxiety, then statistically combine their effect sizes to produce one overall estimate (r = .31). This paper is MOST likely a(n)…",
 ["meta-analysis","systematic review","empirical paper","conceptual paper"],0,
 "A meta-analysis is a ‘study of studies’ that combines results statistically. A systematic review searches systematically but synthesises without pooling effect sizes.")
q(2,2,"Name the paper type","Authors propose a new model explaining how boredom leads to creativity, drawing on earlier theories, but they collect no new data. This is BEST described as a(n)…",
 ["theoretical (conceptual) paper","empirical paper","meta-analysis","conference poster of an experiment"],0,
 "A theoretical/conceptual paper develops or reviews theory without collecting new data.")
q(2,2,"Name the paper type","A review team follows a pre-registered search across five databases, applies strict inclusion and exclusion criteria, reports how many articles were screened out, and then describes the findings in words without pooling them statistically. This is a…",
 ["systematic review","meta-analysis","narrative blog post","empirical study"],0,
 "The systematic search and inclusion criteria make it a systematic review; there's no statistical pooling, so it isn't a meta-analysis.")
q(2,2,"Peer review","Which statement about peer review is CORRECT?",
 ["Experts in the same field evaluate a manuscript before the journal decides whether to publish it.","The authors' friends read the paper and recommend it for publication.","Any article on a university website has been peer-reviewed.","Peer review guarantees that a published finding is true."],0,
 "Peer review is professional gate-keeping by subject-matter experts. It improves quality but does not guarantee truth, and a university website alone doesn't mean peer review.")
q(2,2,"Peer review","Arrange the usual stages of peer review in order: I. Reviewers send comments; II. Editor screens the manuscript; III. Author revises and resubmits; IV. Editor makes a final decision.",
 ["II, I, III, IV","I, II, III, IV","II, III, I, IV","III, II, I, IV"],0,
 "The editor first screens (desk review), then sends it to reviewers, the author revises in response, and the editor makes the final decision.",fixed=True)
q(2,2,"Is it scientific literature?","Which of the following is GREY literature rather than peer-reviewed scientific literature?",
 ["A white paper on youth mental health published by a national NGO","An article in the Journal of Applied Psychology","A meta-analysis in Psychological Bulletin","An empirical study in PLoS ONE"],0,
 "White papers and organisational/government reports are grey literature: they may be useful but are not peer-reviewed by subject experts.")
q(2,2,"Is it scientific literature?","While searching for sources on screen time, you find: I. A government technical report on children's screen use; II. A peer-reviewed article in Child Development; III. A newspaper article quoting a professor; IV. A peer-reviewed meta-analysis in Pediatrics. Which are scientific (peer-reviewed) literature?",
 ["II and IV only","I and II only","I, II and IV only","All of the above"],0,
 "Only the journal article and the meta-analysis went through peer review. A technical report is grey literature and a newspaper article is popular media.",fixed=True)
q(2,3,"Operational vs conceptual","“Procrastination was measured using the 9-item Irrational Procrastination Scale, with higher scores indicating more procrastination.” This sentence is an example of a(n)…",
 ["operational definition","conceptual definition","theoretical framework","hypothesis"],0,
 "An operational definition states how a concept is measured. A conceptual definition explains what the concept means.")
q(2,3,"Operational vs conceptual","Which sentence is a CONCEPTUAL definition?",
 ["“Resilience refers to the capacity to adapt positively in the face of adversity.”","“Resilience was assessed with the 10-item Connor–Davidson Resilience Scale.”","“Participants scoring above 30 were classified as highly resilient.”","“Resilience scores ranged from 0 to 40.”"],0,
 "A conceptual definition explains the meaning of a construct; the other options describe how it was measured or scored (operational).")
q(2,3,"Theoretical framework","Which of the following is the BEST description of a strong theoretical framework?",
 ["An evidence-based argument explaining why and how the variables in the study should be related","A list of every past study that found the same result","A summary of the study's statistical results","A description of the participants and procedure"],0,
 "A theoretical framework explains the why and how of the proposed relationship, supported by evidence. Merely listing consistent findings is not a framework.")
q(2,3,"Theoretical framework","“Past studies found that exercise is related to better mood (Lee, 2018; Tan, 2019; Kumar, 2020; Wong, 2021).” As a theoretical framework, this sentence is WEAK because it…",
 ["…lists consistent findings without explaining why exercise should improve mood.","…cites too many studies.","…uses APA in-text citations.","…is written in the past tense."],0,
 "Listing findings shows that a relationship exists but doesn't explain the mechanism. A framework must explain why/how (e.g., endorphin release, distraction from worry).")
q(2,3,"Theoretical framework","“Self-determination theory proposes that autonomy is a basic psychological need; when teachers support students' autonomy, students internalise learning goals and become more intrinsically motivated.” This theoretical framework uses…",
 ["a formally named theory","an explanatory mechanism only, with no named theory","no clear theoretical framework","a meta-analysis"],0,
 "Self-determination theory is a formally named theory, and the passage uses it to explain why autonomy support should raise motivation.")
q(2,3,"Reading p-values","Which result is statistically significant at the conventional .05 level?",
 ["t(98) = 2.41, p = .018","r = .14, p = .09","F(2, 120) = 1.12, p = .33","r = .20, p = .07 (marginally significant)"],0,
 "Only p < .05 counts as statistically significant. p = .07 or .09 is not significant, even if authors call it ‘marginal’.")
q(2,3,"Reading p-values","A study reports: “Gratitude journaling did not significantly predict happiness, β = .08, p = .21.” What does this mean?",
 ["The result could plausibly have occurred by chance, so there is no reliable evidence that journaling predicts happiness in this sample.","Gratitude journaling definitely has no effect on happiness for anyone.","Gratitude journaling caused a 21% increase in happiness.","The study was not peer-reviewed."],0,
 "p > .05 means the result is not statistically significant: the evidence is insufficient. It doesn't prove there is no effect at all.")
q(2,2,"Which section is this from?","“Participants were 214 undergraduates (128 women) recruited through a university participant pool. They completed the questionnaires online in a single 20-minute session.” This text MOST likely comes from the…",
 ["Method section","Discussion section","Literature review","Abstract's implications"],0,
 "Details of participants and procedure belong in the Method section.")
q(2,2,"Which section is this from?","“One limitation of the present study is its reliance on self-report measures; future studies could include teacher ratings of student engagement.” This statement belongs in the…",
 ["Discussion section","Method section","Results section","Introduction"],0,
 "Limitations and suggestions for future research are part of the Discussion.")
q(2,2,"What a section does (EXCEPT)","The Introduction/literature review of an empirical article usually does all of the following EXCEPT…",
 ["…report the statistical results of the current study.","…define the key constructs.","…present the theoretical framework.","…identify a research gap and state the hypotheses."],0,
 "Current results go in the Results section; the Introduction sets up the study with definitions, theory, the gap and hypotheses.")
q(2,3,"Reliability vs validity","A new stress questionnaire gives nearly identical scores when the same people complete it two weeks apart, but its scores are unrelated to cortisol levels or doctors' ratings of stress. The questionnaire appears to be…",
 ["reliable but possibly not valid","valid but not reliable","both reliable and valid","neither reliable nor consistent"],0,
 "Consistent scores show reliability; failing to relate to other indicators of stress raises doubts about validity (accuracy).")
q(2,2,"Credibility","Which source is the MOST credible for an academic assignment on anxiety treatments?",
 ["A meta-analysis of randomised controlled trials published in a peer-reviewed journal","A celebrity's podcast episode about beating anxiety","A Wikipedia page on anxiety","A forwarded WhatsApp message citing ‘Harvard scientists’"],0,
 "A peer-reviewed meta-analysis of RCTs is the strongest evidence. The others are not peer-reviewed and can't be verified.")

# ---------- T3: Academic writing style (L4-5) ----------
q(3,4,"Spot the writing feature","“These findings suggest that peer support may reduce burnout among nurses.” The underlined words ‘suggest’ and ‘may’ are examples of…",
 ["hedging","nominalisation","lexical density","impersonal construction"],0,
 "Hedging expresses tentativeness and caution, which suits scientific claims based on probabilistic evidence.")
q(3,4,"Spot the writing feature","Changing “We analysed how students reacted to feedback” to “An analysis of students' reactions to feedback was conducted” mainly increases…",
 ["nominalisation and impersonal construction","hedging and telegraphing","informality and personal voice","the number of verbs"],0,
 "The verbs ‘analysed/reacted’ become nouns (‘analysis’, ‘reactions’), and ‘we’ is removed, making the sentence impersonal.")
q(3,4,"Lexical density","Which sentence has the HIGHEST lexical density?",
 ["“Chronic sleep deprivation impairs adolescents' working memory.”","“If you don't get enough sleep for a long time, it can make it harder for you to remember things.”","“It is the case that sleep is something that is quite important for us.”","“So, basically, like, sleep is really, really good for you.”"],0,
 "Lexical density is the proportion of content words (nouns, main verbs, adjectives, adverbs). The first sentence packs the most content into the fewest words.")
q(3,4,"Best rewrite","Which is the BEST nominalised version of: “Because people were exposed to violent media repeatedly, they became less sensitive to violence over time.”",
 ["“Repeated exposure to violent media leads to desensitisation.”","“People who watch violence get used to it.”","“Don't watch violent media.”","“Violent media is bad and people should avoid it.”"],0,
 "‘Exposed’ becomes ‘exposure’ and ‘became less sensitive’ becomes ‘desensitisation’: same meaning, compact noun phrases. The others change the meaning or become informal or moral.")
q(3,5,"Improve the passage","“This study proves beyond doubt that mindfulness cures anxiety in everyone, and therapists must use it with all clients.” Which change would MOST improve this sentence for academic writing?",
 ["Replace absolute claims with hedged ones, e.g., “The findings suggest that mindfulness may reduce anxiety for some clients.”","Add personal anecdotes about friends who tried mindfulness.","Add more exclamation marks to show confidence.","Use more colloquial words so readers can relate."],0,
 "Absolute words (‘proves’, ‘cures’, ‘everyone’, ‘must’) overclaim. Hedging makes the claim match the evidence.")
q(3,5,"Impersonal construction","Which sentence BEST demonstrates impersonal construction?",
 ["“The data were analysed using a paired-samples t-test.”","“I analysed the data and I was so happy with the results.”","“You will see that we analysed the data carefully.”","“We think our analysis is the best.”"],0,
 "Impersonal construction removes personal pronouns and emotion (often using the passive voice), giving distance and objectivity.")
q(3,5,"Drafting process","Which order BEST describes the drafting process taught in the course?",
 ["Free writing → outlining → drafting → editing → polishing","Polishing → drafting → outlining → editing → free writing","Outlining → polishing → free writing → editing → drafting","Drafting → polishing → outlining → free writing → editing"],0,
 "You start by getting ideas down (free writing), organise them (outline), write a draft, edit the content and finally polish the language and format.",fixed=True)
q(3,5,"Drafting process","A student is checking her near-final essay for typos, consistent APA formatting and smooth sentence flow. Which stage of the drafting process is she in?",
 ["Polishing","Free writing","Outlining","Drafting"],0,
 "Polishing is the final stage: surface-level fixes to language and formatting after the content has been edited.")
q(3,4,"Scholarly writing","Scholarly, professionally written work is BEST described as writing that is…",
 ["…objective and informed by evidence.","…persuasive and opinionated.","…personal and emotional.","…casual and conversational."],0,
 "Scholarly writing is objective (impersonal, cautious) and informed (based on evidence and citations).")
q(3,5,"Spot the writing issue","“Many experts say that social media is definitely the main reason why teenagers today are depressed, and this is proven by many studies.” The main problems are…",
 ["absolute claims (no hedging) and vague, unsupported references to ‘many experts’ and ‘many studies’","too much nominalisation and too few verbs","excessive use of impersonal constructions","too many APA citations"],0,
 "‘Definitely’ and ‘proven’ overclaim, and ‘many experts/studies’ need specific citations. Academic writing should hedge and cite evidence.")
q(3,5,"What to include in an email","You are emailing a professor at another university for the first time to ask whether she can share a questionnaire she developed. Which is LEAST necessary to include?",
 ["Your student ID number","A formal salutation such as “Dear Professor Lim,”","A brief introduction of who you are and your university","A clear, specific request and a thank-you"],0,
 "An outside professor has no use for your institution-specific student ID. Salutation, introduction and a clear request are essential.")
q(3,5,"Formality","Which email opening is MOST appropriate when writing to a professor you have never met?",
 ["“Dear Dr. Tan,”","“Hey there!”","“Yo Prof,”","“To whoever reads this,”"],0,
 "First emails to professionals use a formal salutation with the correct title and name.")
q(3,5,"Professional correspondence","Which issues should you consider when writing a FIRST email to a professional? I. Degree of formality; II. How to address the recipient; III. The recipient's personal hobbies; IV. How much to introduce yourself.",
 ["I, II and IV only","I and III only","II and III only","All of the above"],0,
 "Formality, the salutation and a suitable self-introduction matter. The recipient's hobbies are irrelevant to a professional request.",fixed=True)
q(3,5,"Best rewrite","Which is the most academically appropriate rewrite of: “Lots of kids these days are super stressed out because of exams.”",
 ["“Examination-related stress is prevalent among school-aged children.”","“Kids are really stressed because exams suck.”","“Exams are causing a crazy amount of stress for kids nowadays.”","“I think kids are stressed by exams.”"],0,
 "The academic version is objective, nominalised (‘examination-related stress’), impersonal and free of slang and personal opinion.")

# ---------- T4: Conducting & writing a literature review (L6-7) ----------
q(4,6,"Search strategy","You are reviewing research on phubbing (ignoring someone to use your phone). Which strategy would make your search LEAST efficient?",
 ["Reading general trends in all of social psychology first","Searching databases with keywords such as ‘phubbing’ and ‘partner phone snubbing’","Checking the reference list of a key phubbing article","Combining ‘phubbing’ with ‘relationship satisfaction’ using AND"],0,
 "A search across all of social psychology is far too broad; targeted keywords, Boolean operators and reference lists are efficient.")
q(4,6,"Keywords","Why are keywords important when conducting a literature search?",
 ["They help you find relevant articles in databases and quickly judge whether an article fits your topic.","They guarantee that every article found is peer-reviewed.","They replace the need to read the abstract.","They are only needed for the reference list."],0,
 "Keywords drive database searches and signal an article's focus, helping you decide what to read in detail and what to set aside.")
q(4,6,"Process of a literature review","Which sequence BEST reflects the process of conducting a literature review?",
 ["Search → quick read → assess relevance → critical reading → extract and organise","Critical reading → search → extract → quick read → assess relevance","Extract and organise → search → critical reading → quick read","Assess relevance → extract → search → quick read → critical reading"],0,
 "You search, skim (quick read), decide on relevance, read the relevant ones critically, then extract and organise. The lecture notes the process need not be strictly linear.",fixed=True)
q(4,6,"Relevance selection","Your review is on how exercise affects exam anxiety in university students. You find: I. An RCT on aerobic exercise and test anxiety in undergraduates; II. A study on exercise and blood pressure in older adults; III. A meta-analysis on physical activity and anxiety in young adults; IV. A study on caffeine and exam performance. Which should you include?",
 ["I and III only","I, II and III only","II and IV only","All of the above"],0,
 "Articles I and III directly address exercise and anxiety in the right population. II (blood pressure, older adults) and IV (caffeine) are too distant.",fixed=True)
q(4,7,"Concept- vs author-centric","Which paragraph opening shows a CONCEPT-centric literature review?",
 ["“Social comparison is one pathway linking Instagram use to low self-esteem (Lee, 2019; Tan & Ng, 2021).”","“Lee (2019) studied Instagram. Then Tan and Ng (2021) studied Instagram too.”","“The first article I read was by Lee (2019).”","“Lee (2019) was published in a good journal.”"],0,
 "Concept-centric reviews organise around ideas/themes and synthesise several sources. Author-centric reviews summarise one author after another.")
q(4,7,"Research gap","A research gap is considered STRONG when…",
 ["…addressing it would meaningfully improve current knowledge or practice.","…nobody has studied the topic simply because it is unusual.","…it is based on the researcher's personal curiosity alone.","…it repeats a gap already filled by a meta-analysis."],0,
 "‘Never been done’ isn't enough. A strong gap matters: filling it advances theory or helps practice.")
q(4,7,"Research gap","Which statement presents the STRONGEST research gap?",
 ["“Although sleep and memory are linked in Western samples, no study has tested whether shift work disrupts memory consolidation in Malaysian nurses, a group with high error-related patient risk.”","“No one has studied whether people who like cats sleep better than people who like durians.”","“This topic is interesting to me.”","“Many studies have examined sleep and memory.”"],0,
 "It identifies what is unknown, in which population, and why it matters. The others are trivial, personal or not gaps at all.")
q(4,7,"Classify the implication","A study finds that teachers' autonomy support predicts students' motivation. Which is a THEORETICAL implication?",
 ["“The findings extend self-determination theory to Malaysian secondary classrooms.”","“Schools should train teachers to give students more choice in assignments.”","“Future research should include primary-school students.”","“The study used only self-report measures.”"],0,
 "A theoretical implication is the ‘so what’ for researchers and theory. The others are a practical implication, a future direction and a limitation.")
q(4,7,"Classify the implication","Which statement is a PRACTICAL implication?",
 ["“Universities could introduce peer-mentoring programmes to reduce first-year loneliness.”","“The results support the belongingness hypothesis.”","“The findings challenge existing models of loneliness.”","“The sample was drawn from one university only.”"],0,
 "Practical implications tell practitioners or policy-makers what to do with the findings.")
q(4,7,"What a section does (EXCEPT)","A literature review should do all of the following EXCEPT…",
 ["…report the limitations of the current, proposed study.","…define key concepts.","…logically connect the variables.","…argue why the proposed research area is important."],0,
 "The literature review critiques PAST research; limitations of the current study appear in the Discussion.")
q(4,7,"Broad-narrow-broad","A literature review that follows the broad-narrow-broad approach would MOST likely…",
 ["…start with the general importance of the topic, narrow to the specific gap and research question, then broaden to the wider significance.","…start with the hypothesis and then list every study alphabetically.","…describe the statistical analysis first.","…narrow to one study and never return to the bigger picture."],0,
 "Broad-narrow-broad moves from the wide context to the specific study and back out to why it matters.")
q(4,7,"Strongest rationale","“Many people use ‘white noise’ apps to fall asleep, and app companies claim they reduce anxiety, but little research has tested these claims.” The STRONGEST rationale for studying this is that…",
 ["…testing the claimed benefits can show whether such apps actually improve sleep and anxiety.","…the researcher personally enjoys white noise.","…the topic is new and trendy on social media.","…it could be published in many different journals."],0,
 "The strongest rationale links the gap (untested claims) to a meaningful contribution (evidence on real benefits). Novelty or personal interest alone is weak.")
q(4,7,"What belongs in a literature review","When writing a literature review, assertions should be presented with…",
 ["…support from past research.","…the current study's statistical results.","…personal opinions about the topic.","…quotes from social media users."],0,
 "Every claim in a literature review needs evidence from past research (citations) to build a persuasive argument.")

# ---------- T5: Academic integrity, paraphrasing & APA (L8) ----------
q(5,8,"Paraphrasing","Which BEST describes effective paraphrasing?",
 ["Expressing the original idea in your own words and sentence structure, with a citation","Changing a few words to synonyms but keeping the original sentence structure","Copying the sentence and adding quotation marks without a citation","Summarising the idea without citing because it is now in your own words"],0,
 "A paraphrase changes both words and structure, keeps the meaning, and still needs a citation. Synonym-swapping is ‘patchwriting’ (a form of plagiarism).")
q(5,8,"Plagiarism","Which of these is plagiarism?",
 ["Using an author's idea in your own words without citing them","Quoting a sentence word-for-word in quotation marks with author, year and page","Paraphrasing an idea and citing the original source","Citing a secondary source using ‘as cited in’"],0,
 "Using someone else's idea without credit is plagiarism, even if the words are your own.")
q(5,8,"In-text citation","What is the correct APA 7th-edition first in-text citation for a paper by Ahmad, Lim, and Kaur (2021)?",
 ["(Ahmad et al., 2021)","(Ahmad, Lim, & Kaur, 2021)","(Ahmad, Lim, Kaur, 2021)","(Ahmad and others, 2021)"],0,
 "In APA 7, works with three or more authors use ‘et al.’ from the first citation.")
q(5,8,"In-text citation","Which is the correct APA 7 parenthetical citation for a paper by two authors, Tan and Wong (2019)?",
 ["(Tan & Wong, 2019)","(Tan and Wong, 2019)","(Tan et al., 2019)","(Tan, Wong 2019)"],0,
 "Two authors are always both named. Use ‘&’ inside parentheses and ‘and’ in the running text: Tan and Wong (2019).")
q(5,8,"In-text citation","You cite two 2020 articles by the same author, Rahman. How should they appear in text?",
 ["(Rahman, 2020a, 2020b)","(Rahman, 2020, 2020)","(Rahman, 2020; Rahman, 2020)","(Rahman, 2020 & 2020)"],0,
 "Add lowercase letters after the year (a, b) to tell apart works by the same author in the same year, matching the reference list.")
q(5,8,"Direct quotations","Which is the correct APA format for a short direct quotation?",
 ["Stress is “a state of mental tension” (Chen, 2018, p. 42).","Stress is a state of mental tension (Chen, 2018).","Stress is “a state of mental tension” (Chen).","Stress is ‘a state of mental tension’ Chen 2018 page 42."],0,
 "Short direct quotes need quotation marks plus author, year and page number.")
q(5,8,"Primary vs secondary","You read about Bowlby's (1969) attachment theory in a 2015 textbook by Santrock but never read Bowlby's original book. How should you cite it in text?",
 ["(Bowlby, 1969, as cited in Santrock, 2015)","(Bowlby, 1969)","(Santrock, 1969)","(Bowlby & Santrock, 2015)"],0,
 "This is a secondary citation: name the original work and the source you actually read. Only Santrock (2015) goes in the reference list.")
q(5,8,"Primary vs secondary","Which statement about primary and secondary sources is CORRECT?",
 ["A primary source reports the original study; a secondary source describes someone else's work.","A secondary source is always more reliable than a primary source.","Textbooks are primary sources of the studies they describe.","You should list both the primary and secondary source in your reference list when using ‘as cited in’."],0,
 "Original research articles are primary sources; textbooks and reviews describing them are secondary. With ‘as cited in’, only the secondary source goes in the reference list.")
q(5,8,"APA formatting","In an APA 7 reference for a journal article, which elements are italicised?",
 ["The journal name and the volume number","The article title and the issue number","The authors' names","The DOI and the page numbers"],0,
 "Italicise the journal name and volume; the issue number (in brackets), article title and DOI are not italicised.")
q(5,8,"APA formatting","Which is the correct APA 7 reference format for a journal article?",
 ["Lim, S. H., & Raj, P. (2020). Loneliness and smartphone use in adolescents. Journal of Youth Studies, 23(4), 512–528. https://doi.org/10.1080/xxxx (journal name and volume in italics)","Lim, S. H. and Raj, P. 2020. Loneliness And Smartphone Use In Adolescents. Journal of Youth Studies. 23. 4. 512–528.","S. H. Lim & P. Raj (2020) “Loneliness and smartphone use in adolescents,” Journal of Youth Studies, pp. 512–528.","Lim & Raj, Journal of Youth Studies (2020), Loneliness and smartphone use."],0,
 "APA 7: surnames with initials and ‘&’, year in brackets, article title in sentence case, journal name and volume italicised, issue in brackets, pages, DOI as a URL.")
q(5,8,"APA formatting","Which is the correct APA 7 format for a chapter in an edited book?",
 ["Ng, K. (2019). Coping with exam stress. In R. Ali (Ed.), Student wellbeing (pp. 45–60). Penguin. (book title in italics)","Ng, K. (2019). Coping with exam stress. Student wellbeing, Ali, R., Penguin, 45–60.","Ali, R. (Ed.). (2019). Ng, K., Coping with exam stress, pp. 45–60.","Ng, K. 2019, ‘Coping with exam stress’, in Student Wellbeing, Penguin."],0,
 "Chapter author, year, chapter title, then ‘In’ + editor initials and surname (Ed.), italicised book title, page range in brackets, publisher.")
q(5,8,"APA formatting","In APA 7, the title of a BOOK in the reference list is written in…",
 ["italics and sentence case","bold and title case","quotation marks and title case","plain text, all capitals"],0,
 "Book titles are italicised and in sentence case (only the first word, the first word after a colon and proper nouns are capitalised).")

# ---------- T6: Logical reasoning & arguments (L10-12) ----------
q(6,10,"Is it an argument?","Which of the following is LEAST likely to be considered an argument?",
 ["“Nothing anyone says will change my mind: K-pop is the best music ever.”","“Regular exercise reduces depressive symptoms, so universities should fund campus gyms.”","“Because the sample was small, the study's results may not generalise.”","“Online learning is less effective than face-to-face learning for practical skills.”"],0,
 "An argument offers claims that can be tested or debated. Refusing to change your mind is a personal position, not an argument.")
q(6,10,"Propositions","Which sentence is a PROPOSITION (a statement that can be true or false)?",
 ["“Malaysia has 13 states.”","“Please close the door.”","“What time is the exam?”","“Wow!”"],0,
 "A proposition asserts something that is either true or false. Commands, questions and exclamations are not propositions.")
q(6,10,"Why we argue","An argument is LEAST appropriate for…",
 ["…telling a waiter which dish you would like to order.","…persuading your group to choose a better research topic.","…reaching a compromise with your housemates about chores.","…convincing a lecturer to extend a deadline for a valid reason."],0,
 "Arguments are used to persuade, convince or compromise. Simply stating your food order needs no premises or conclusion.")
q(6,10,"Valid? Sound?","Premise 1: All psychologists study behaviour. Premise 2: Dr. Aisha studies behaviour. Conclusion: Dr. Aisha is a psychologist. This deductive argument is…",
 ["invalid and unsound","valid and sound","valid but unsound","invalid but sound"],0,
 "The conclusion doesn't necessarily follow: biologists and teachers study behaviour too (affirming the consequent). An invalid argument can never be sound.")
q(6,10,"Valid? Sound?","Premise 1: All fish can fly. Premise 2: Salmon are fish. Conclusion: Salmon can fly. This argument is…",
 ["valid but unsound","valid and sound","invalid and unsound","invalid but sound"],0,
 "The structure guarantees the conclusion IF the premises are true, so it is valid. Premise 1 is false, so it is unsound.")
q(6,10,"Valid? Sound?","Premise 1: All humans are mortal. Premise 2: Socrates is a human. Conclusion: Socrates is mortal. This argument is…",
 ["valid and sound","valid but unsound","invalid and unsound","invalid but sound"],0,
 "The structure is valid and both premises are true, so it is sound.")
q(6,10,"Valid? Sound?","Which statement about deductive arguments is TRUE?",
 ["An argument can be valid but unsound, but it can never be sound but invalid.","An argument can be sound but invalid if its premises are true.","Validity depends on whether the conclusion is true in real life.","All inductive arguments are valid."],0,
 "Soundness = validity + true premises, so a sound argument must be valid. Validity is about structure, not the truth of the conclusion.")
q(6,10,"Complete the argument","Premise 1: Gratitude journaling increases positive emotions. Premise 2: ______. Conclusion: Gratitude journaling improves well-being. Which premise makes this argument VALID?",
 ["Increased positive emotions improve well-being.","Many people keep gratitude journals.","Journaling takes only ten minutes a day.","Some people feel embarrassed writing about gratitude."],0,
 "To be valid, the missing premise must link the middle term (positive emotions) to the conclusion (well-being).")
q(6,11,"Strengthen or weaken","Premise 1: Siti attended every PSY113 lecture. Premise 2: Students who attend every lecture usually pass PSY113. Conclusion: Siti will probably pass PSY113. Which premise would WEAKEN this argument?",
 ["Siti slept through most of the lectures she attended.","Siti also completed all the practice questions.","The PSY113 exam questions are based on the lecture content.","Siti's study group meets weekly."],0,
 "Sleeping through lectures undermines the link between attendance and learning, so it weakens the conclusion. The others strengthen it.")
q(6,11,"Strengthen or weaken","Premise 1: The new café near campus uses fresh ingredients. Premise 2: Cafés that use fresh ingredients usually serve good food. Conclusion: The new café probably serves good food. Which premise would STRENGTHEN this argument?",
 ["Ninety percent of 500 online reviews rate its food as excellent.","The café recently changed its chef to someone with no experience.","The café has had two food-poisoning complaints this month.","The café is very expensive."],0,
 "A large number of positive reviews adds supporting evidence. The others weaken the argument or are irrelevant.")
q(6,11,"Inductive arguments","Which statement about inductive arguments is CORRECT?",
 ["They can be strong or weak, are technically invalid, and can be defeated by new information.","They are judged as valid or invalid, just like deductive arguments.","A strong inductive argument guarantees that its conclusion is true.","Adding premises can never change the strength of an inductive argument."],0,
 "Inductive arguments are judged by strength, are never deductively valid, and are defeasible: new premises can strengthen or weaken them.")
q(6,11,"Generalising","A study of 30 volunteers from one gym finds that protein shakes improve mood. Which change would MOST improve the ability to generalise this finding?",
 ["A large, randomly selected sample from different settings and backgrounds","Asking the same 30 volunteers again a week later","Only recruiting people who already love protein shakes","Reporting the result with more confidence"],0,
 "Inductive generalisation is stronger with a large, representative sample and objective sampling. A biased sample or more confident wording doesn't help.")
q(6,11,"Over-generalisation","A large study finds that people who own dogs report slightly lower loneliness. Which conclusion is an OVER-GENERALISATION?",
 ["“Everyone who feels lonely should get a dog to cure their loneliness.”","“Dog ownership is associated with slightly lower loneliness.”","“Other variables, such as going outdoors more, might explain the link.”","“The relationship should be tested experimentally before drawing causal conclusions.”"],0,
 "Claiming a cure for everyone goes far beyond a small correlational association.")
q(6,11,"Falsifiability","Which claim is NOT falsifiable?",
 ["“Invisible energy beings sometimes influence our moods in ways no instrument can ever detect.”","“Students who sleep more than seven hours score higher on memory tests.”","“Mindfulness training reduces self-reported stress.”","“Caffeine improves reaction time.”"],0,
 "A claim that no observation could ever disprove is not falsifiable, so it can't be tested scientifically.")
q(6,11,"Falsifiability","Why is falsifiability important for scientific progress?",
 ["Because claims that can be tested and potentially shown false allow evidence to correct and refine theories.","Because it guarantees that every theory is correct.","Because it means scientists never need to collect data.","Because only falsified theories can be published."],0,
 "Science advances by testing claims that could be proven wrong; unfalsifiable claims can't be corrected by evidence.")
q(6,12,"Spot the fallacy","“If we let students resubmit one assignment, soon they'll want to resubmit every exam, then they'll stop studying altogether, and the university's reputation will collapse.” This is the…",
 ["slippery slope fallacy","false dichotomy","circular argument","red herring"],0,
 "A slippery slope claims one small step will inevitably lead to a chain of extreme consequences without evidence for each link.")
q(6,12,"Spot the fallacy","“You either support banning all video games, or you don't care about children's safety.” This is a…",
 ["false dichotomy","false equivalence","straw man","slippery slope"],0,
 "A false dichotomy presents only two options when many others exist.")
q(6,12,"Spot the fallacy","Speaker A: “We should reduce sugar in school canteens.” Speaker B: “So you want to ban all food that children enjoy? That's ridiculous.” Speaker B commits a…",
 ["straw man fallacy","circular argument","appeal to popular assent","false equivalence"],0,
 "A straw man misrepresents the opponent's position (reducing sugar ≠ banning enjoyable food) so it is easier to attack.")
q(6,12,"Spot the fallacy","“This therapy works because it is effective, and we know it is effective because it works.” This is a…",
 ["circular argument","red herring","slippery slope","false dichotomy"],0,
 "A circular argument uses its conclusion as its own premise.")
q(6,12,"Spot the fallacy","When asked about rising student-loan debt, a politician replies, “What's important is that our football team won the championship this year!” This is a…",
 ["red herring","straw man","false dichotomy","circular argument"],0,
 "A red herring changes the subject to distract from the real issue.")
q(6,12,"Spot the fallacy","“Banning junk-food adverts for children is just like banning books — both limit freedom.” This is BEST described as…",
 ["false equivalence","circular reasoning","ambiguity","slippery slope"],0,
 "False equivalence treats two things as equal because they share one feature, ignoring major differences.")
q(6,12,"Spot the fallacy","“Millions of people buy this detox tea, so it must work.” This is an…",
 ["appeal to popular assent (a fallacy of relevance)","ambiguity fallacy","circular argument","false dichotomy"],0,
 "Popularity is irrelevant to whether a claim is true, so this is a fallacy of relevance (appeal to popular assent/bandwagon).")
q(6,12,"Spot the fallacy","“The sign said ‘Fine for parking here’, so I parked there and now I have a fine!” The confusion comes from which fallacy?",
 ["Ambiguity","Red herring","False equivalence","Slippery slope"],0,
 "The word ‘fine’ has two meanings (‘allowed’ vs ‘a penalty’). Ambiguity fallacies exploit words with more than one meaning.")
q(6,12,"Spot the fallacy","“You should vote for Candidate Y. Everyone in our village supports him, and if you don't, you clearly hate our community.” Which fallacies are present? I. Appeal to popular assent; II. False dichotomy; III. Circular argument; IV. Red herring.",
 ["I and II only","I and III only","II and IV only","III and IV only"],0,
 "‘Everyone supports him’ is an appeal to popular assent; ‘vote for him or you hate our community’ is a false dichotomy.",fixed=True)
q(6,12,"Spot the fallacy","“Our famous guru, who has millions of followers, says this crystal cures anxiety, so it must be true.” This is MOST likely an…",
 ["appeal to (false) authority","ambiguity fallacy","slippery slope","straw man"],0,
 "Fame or follower count isn't expertise or evidence. Relying on a non-expert authority is a fallacy of relevance.")

# ---------- T7: Critiquing scientific research (L14) ----------
q(7,14,"Critiquing research","When critiquing the METHOD section of a published article, which aspects should you evaluate?",
 ["All of the above","Whether the measures were reliable and valid","Whether the sample was adequate and appropriate","Whether the procedure was (mostly) free of bias"],0,
 "A method critique covers measures, sample and procedure. All three affect how far you can trust the results.",fixed=True)
q(7,14,"Critiquing research","Which statement reflects the RIGHT attitude when reading a published scientific article?",
 ["Being published doesn't mean an article is perfect; its claims should still be scrutinised.","If it is published, every conclusion must be correct.","Only articles that agree with your view are worth critiquing.","You should only read the abstract because the rest repeats it."],0,
 "Quality varies even among ‘scientific’ articles, so readers should question definitions, methods, results and conclusions.")
q(7,14,"Critiquing research","A cross-sectional survey concludes, “Instagram use causes low self-esteem.” The MOST important critique is that…",
 ["…a cross-sectional correlational design can't establish causation, so the conclusion overclaims.","…the authors should have used fewer participants.","…self-esteem is not a psychological variable.","…the article should not cite past research."],0,
 "Causal language needs an experimental (or at least longitudinal) design. A one-time survey shows only an association.")
q(7,14,"Suggest an improvement","A study on stress and sleep used only first-year students from one private university. Which suggestion would BEST improve the study's generalisability?",
 ["Recruit students from several universities and year levels, using probability sampling where possible","Repeat the study with the same students","Use more hedging language in the Discussion","Add more references to the literature review"],0,
 "A more diverse, representative sample improves generalisability. Rewording or extra references don't change who the findings apply to.")
q(7,14,"Critiquing research","Which question checks whether an article's Discussion is complete?",
 ["Does it explain the theoretical and practical significance of the findings?","Does it describe the questionnaire items in full?","Does it list the participants' names?","Does it repeat the abstract word for word?"],0,
 "A good Discussion interprets the findings and explains their theoretical and practical implications, along with limitations and future directions.")
q(7,14,"Critiquing research","An article says, “Participants completed several questionnaires,” but never names the scales or explains how variables were scored. The BEST critique is that…",
 ["…the method lacks enough detail for readers to evaluate or replicate the study.","…the article has too many hypotheses.","…the results are definitely false.","…questionnaires should never be used in psychology."],0,
 "A method section must give enough detail (named measures, scoring, procedure) for readers to judge quality and replicate the study.")
q(7,14,"Critiquing research","Which of the following is a LIMITATION rather than a suggestion for future research?",
 ["“All data were self-reported, which may have introduced social desirability bias.”","“Future studies could add teacher ratings to verify students' reports.”","“Future research could test the model longitudinally.”","“Researchers could replicate the study in rural schools.”"],0,
 "A limitation describes a weakness of the current study; the others suggest what future studies could do about it.")

# ---------- Abstract-based sets (like Q48-50 of the past paper) ----------
AB1=("Read the abstract: “This cross-sectional study examined whether daily social media use and fear of missing out (FoMO) were related to sleep quality among 312 Malaysian undergraduates (180 women, M age = 20.4, SD = 1.6). Drawing on displacement theory, which proposes that time spent on media displaces time for sleep, we hypothesised that both social media use and FoMO would be negatively related to sleep quality. Results showed that FoMO was negatively related to sleep quality (r = −.29, p < .001), whereas daily social media use was not significantly related to sleep quality (r = −.08, p = .17). The findings suggest that the psychological need to stay connected, rather than time online, may matter more for students' sleep.”\n\n")
q(2,2,"Abstract-based questions",AB1+"Which of the following is TRUE of the abstract?",
 ["Only one of the two hypotheses was supported.","Both hypotheses were supported.","The study used a longitudinal design.","Social media use was positively related to sleep quality."],0,
 "FoMO was significantly related to sleep (p < .001), but social media use was not (p = .17), so only one hypothesis was supported.",set_="ab1")
q(2,2,"Abstract-based questions",AB1+"Which is the MOST LIKELY research question for this study?",
 ["Are social media use and FoMO related to sleep quality among Malaysian undergraduates?","Does sleep quality cause FoMO among Malaysian undergraduates?","Is displacement theory true for all age groups?","Do women sleep better than men?"],0,
 "The study tested whether two predictors relate to sleep quality in this population. Its cross-sectional design can't test causal direction.",set_="ab1")
q(2,2,"Abstract-based questions",AB1+"Which statement about the abstract is FALSE?",
 ["The findings show that FoMO causes poor sleep.","Displacement theory is used as the theoretical framework.","The sample included more women than men.","The authors use hedging language when interpreting the findings."],0,
 "A cross-sectional correlation can't show causation, so ‘FoMO causes poor sleep’ is false. The other statements are accurate.",set_="ab1")
AB2=("Read the abstract: “Building on the broaden-and-build theory of positive emotions, this experiment tested whether watching a funny video before a creativity task would improve performance. Ninety participants were randomly assigned to watch a comedy clip, a neutral documentary clip, or a sad clip before completing the Alternative Uses Task. Participants in the comedy condition generated significantly more creative ideas (M = 14.2) than those in the neutral (M = 10.1) and sad (M = 9.6) conditions, F(2, 87) = 8.43, p < .001. The neutral and sad conditions did not differ. These findings support the idea that positive emotions broaden people's thinking, and suggest that brief positive breaks could be used to boost creativity in workplaces.”\n\n")
q(2,2,"Abstract-based questions",AB2+"What is the independent variable in this study?",
 ["Type of video watched (comedy, neutral, sad)","Number of creative ideas generated","The Alternative Uses Task","Broaden-and-build theory"],0,
 "The manipulated variable (IV) is the video condition; creative ideas (measured by the Alternative Uses Task) are the DV.",set_="ab2")
q(2,2,"Abstract-based questions",AB2+"Which sentence of the abstract states a PRACTICAL implication?",
 ["“…brief positive breaks could be used to boost creativity in workplaces.”","“These findings support the idea that positive emotions broaden people's thinking…”","“Ninety participants were randomly assigned…”","“The neutral and sad conditions did not differ.”"],0,
 "A practical implication tells practitioners (e.g., employers) what to do. Supporting broaden-and-build theory is a theoretical implication.",set_="ab2")
q(2,2,"Abstract-based questions",AB2+"Which conclusion is justified by the design of this study?",
 ["Watching a funny video can cause an increase in creative performance.","Sad moods permanently reduce creativity.","Comedy improves every type of thinking for everyone.","Creativity causes people to enjoy comedy."],0,
 "Random assignment and manipulation allow a causal conclusion about the comedy video's effect on this task, but not about permanent effects or all types of thinking.",set_="ab2")

# fixed-order questions: keep "All of the above" last, otherwise rotate so the answer isn't always A
for i,d in enumerate(Q):
    if not d.get("fixed"):continue
    right=d["opts"][d["a"]]
    if right.startswith("All of the above"):
        d["opts"]=d["opts"][1:]+[right]
    else:
        k=i%4;d["opts"]=d["opts"][k:]+d["opts"][:k]
        d["opts"]=[o for o in d["opts"] if not o.startswith("All of the above")]+[o for o in d["opts"] if o.startswith("All of the above")]
    d["a"]=d["opts"].index(right)
out=pathlib.Path(__file__).resolve().parent.parent/"final-mcq.json"
json.dump(Q,open(out,"w"),ensure_ascii=False,indent=0)
print(len(Q),"questions ->",out)
from collections import Counter;print(Counter(x["tip"] for x in Q))
