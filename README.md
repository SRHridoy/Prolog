# Prolog (Bangla) — Exam AI Notes/Tutorial

এই workspace টা Prolog (বিশেষ করে SWI‑Prolog) শেখার জন্য সাজানো।
আপনি আগে **Practice** ফোল্ডার ধরে বেসিক শিখবেন, তারপর **Sheet a to K** ধরে ধাপে ধাপে advanced টপিক (backtracking, recursion, expert system, DCG parser ইত্যাদি) করবেন।

## 0) কী লাগবে (Windows)

1. **SWI‑Prolog** ইনস্টল করুন (Google: “SWI‑Prolog download”).
2. এই প্রজেক্ট ফোল্ডার VS Code / File Explorer থেকে খুলুন।

## 1) Prolog রান করার নিয়ম (সবচেয়ে জরুরি)

SWI‑Prolog খুলে এই প্রজেক্টের root folder এ গিয়ে ফাইল consult করুন।

### 1.1 ফাইল লোড (consult)

Prolog console এ:

```prolog
% Practice ফোল্ডার (path এ space নেই)
?- ['Practice/01_facts_and_predicates.pl'].

% Sheet a to K ফোল্ডার (folder name এ space আছে, তাই quote দরকার)
?- ['Sheet a to K/a_simple_facts.pl'].
```

নোট:

- path এ space থাকলে `'...'` quote ব্যবহার করুন।
- Windows হলেও Prolog path হিসেবে `/` ব্যবহার করলে সাধারণত সহজে কাজ করে।

### 1.2 Query চালানো

ফাইল load করার পরে Prolog prompt এ query লিখবেন:

```prolog
?- male(X).
?- parent(rafiq, X).
```

Result multiple হলে `;` চাপলে পরের solution দেখাবে।

### 1.3 Stop / Exit

```prolog
?- halt.
```

## 2) ছোট Cheat‑Sheet (দ্রুত বুঝার জন্য)

### 2.1 Fact, Rule, Query

- **Fact**: সত্য কথা/ডেটা
    - `male(umar).`
- **Rule**: শর্ত দিয়ে সম্পর্ক বের করা
    - `father(X,Y) :- parent(X,Y), male(X).`
- **Query**: প্রশ্ন
    - `?- father(rafiq, Child).`

### 2.2 Variable

- Variable বড় হাতের অক্ষর দিয়ে শুরু: `X`, `Name`, `Child`
- `_` (underscore) মানে “ignore/skip variable”

### 2.3 Unification vs Arithmetic

- `=` unification (মিলানো)
- `is` arithmetic evaluation

```prolog
?- X = 5+7.
X = 5+7.

?- X is 5+7.
X = 12.
```

### 2.4 Comparisons

- `>`, `<`, `>=`, `=<`, `=:=` (numeric equal)
- `\=` (not unifiable)

### 2.5 Useful built‑in

- `listing(predicate_name).` → ঐ predicate এর সব fact/rule দেখায়

## 3) Learning Path — Practice folder (Step‑by‑step)

নিচের order এ করলেই সবচেয়ে সহজ হবে:

### 3.1 [Practice/01_facts_and_predicates.pl](Practice/01_facts_and_predicates.pl)

**আপনি শিখবেন:** fact লেখা, simple predicate

Try:

```prolog
?- likes(umar, sweet).
?- male(umar).
?- loves(hridoy, umar).
```

### 3.2 [Practice/02_rule_and_lisitng.pl](Practice/02_rule_and_lisitng.pl)

**আপনি শিখবেন:** rule (father/mother), `listing/1`

Try:

```prolog
?- father(abid, X).
?- mother(riya, X).
?- listing(male).
```

### 3.3 [Practice/03_mathematical.pl](Practice/03_mathematical.pl)

**আপনি শিখবেন:** arithmetic (`is`) দিয়ে যোগ/বিয়োগ/গুণ/ভাগ

Try:

```prolog
?- add_example(X).
?- pow_example(P).
?- X is 10/2.
```

### 3.4 [Practice/04_min_max_underscore.pl](Practice/04_min_max_underscore.pl)

**আপনি শিখবেন:** `max/2`, `min/2`, `_` দিয়ে ignore করা

Try:

```prolog
?- X is max(7,12).
?- Y is min(12,2).
?- division(_, _, Z).
```

### 3.5 [Practice/06_intro_user_input.pl](Practice/06_intro_user_input.pl)

**আপনি শিখবেন:** user input (`read/1`), output (`write/1`, `nl/0`)

Run:

```prolog
?- intro.
```

নোট: `read/1` দিলে input শেষে অবশ্যই `.` দিতে হয় (যেমন `sohan.`)।

### 3.6 [Practice/05_taking_user_input.pl](Practice/05_taking_user_input.pl)

**আপনি শিখবেন:** দুইটা সংখ্যা ইনপুট নিয়ে যোগফল

Run:

```prolog
?- go.
```

### 3.7 [Practice/07_avg.pl](Practice/07_avg.pl)

**আপনি শিখবেন:** ৩টা সংখ্যা নিয়ে average

Run:

```prolog
?- avg.
```

### 3.8 [Practice/08_comparision.pl](Practice/08_comparision.pl)

**আপনি শিখবেন:** if‑else style `(Condition -> Then ; Else)` / multiple conditions

Run:

```prolog
?- compare.
```

### 3.9 [Practice/09_family_tree.pl](Practice/09_family_tree.pl)

**আপনি শিখবেন:** family tree rules (father/mother/sibling/brother/sister/grandfather)

Try:

```prolog
?- father(X, umar).
?- sibling(tanha, tasin).
?- brother(X, tanha).
?- grandfather(X, umar).
```

## 4) Index — Sheet a to K (ভালোভাবে ব্যাখ্যা + কী শিখবে)

এখানে প্রতিটা “Sheet” আলাদা concept শেখায়। Practice শেষ করে এখান থেকে শুরু করুন।

### A) [Sheet a to K/a_simple_facts.pl](Sheet%20a%20to%20K/a_simple_facts.pl)

**Topic:** simple facts (family + food preferences)

Try:

```prolog
?- parent(hridoy, X).
?- likes(rupa, X).
?- female(X).
```

### B) [Sheet a to K/b_complex_relationships_rules.pl](Sheet%20a%20to%20K/b_complex_relationships_rules.pl)

**Topic:** complex rules (father/mother/grandfather/grandmother/sibling)

Try:

```prolog
?- father(rafiq, X).
?- grandfather(rafiq, X).
?- sibling(tanha, X).
```

### C) [Sheet a to K/c_arithmatic_predicates.pl](Sheet%20a%20to%20K/c_arithmatic_predicates.pl)

**Topic:** arithmetic predicates (addition/subtraction/…)

Try:

```prolog
?- addition(5, 5, Z).
?- remainder(10, 3, R).
?- power(2, 10, P).
```

### D1) [Sheet a to K/d_backtraking.pl](Sheet%20a%20to%20K/d_backtraking.pl)

**Topic:** backtracking (cut ছাড়া)

এই ফাইলে cut (`!`) নাই, তাই এক query থেকে multiple solution আসতে পারে।

Try:

```prolog
?- grade(99, X).
```

### D2) [Sheet a to K/d_backtracking_and_cut.pl](Sheet%20a%20to%20K/d_backtracking_and_cut.pl)

**Topic:** cut (`!`) ব্যবহার করে unwanted backtracking আটকানো

Try:

```prolog
?- grade(99, X).
?- grade(40, X).
```

### E1) [Sheet a to K/e_recursive_predicates_factorial.pl](Sheet%20a%20to%20K/e_recursive_predicates_factorial.pl)

**Topic:** recursion (factorial)

Try:

```prolog
?- factorial(6, F).
```

### E2) [Sheet a to K/e_fibonacchi_recursive.pl](Sheet%20a%20to%20K/e_fibonacchi_recursive.pl)

**Topic:** recursion (fibonacci)

Try:

```prolog
?- fibonacchi(10, F).
```

### F) [Sheet a to K/f_medical_diagonosis_expert_system.pl](Sheet%20a%20to%20K/f_medical_diagonosis_expert_system.pl)

**Topic:** mini expert system (symptom → disease → treatment)

Try:

```prolog
?- disease(X), treatment(X, Y).
```

আইডিয়া: পরে আপনি `symptom/1` কে user input দিয়ে dynamic করলে এটা আরও বাস্তব হবে।

### G) [Sheet a to K/g_language_parser.pl](Sheet%20a%20to%20K/g_language_parser.pl)

**Topic:** DCG (grammar) দিয়ে sentence parse

Try:

```prolog
?- phrase(sentence, [the, girl, likes, a, boy]).
?- phrase(sentence, [the, boy, an, eats]).
```

### H) [Sheet a to K/h_travel_recommendaton_system.pl](Sheet%20a%20to%20K/h_travel_recommendaton_system.pl)

**Topic:** recommendation system (destination rules)

Try:

```prolog
?- recommend(X).
?- destination(X, warm, medium, swimming).
```

### I) [Sheet a to K/i_food_recommendation.pl](Sheet%20a%20to%20K/i_food_recommendation.pl)

**Topic:** food recommendation (diet + cuisine)

Try:

```prolog
?- recommend_dish(X, nonveg, bengali).
?- recommend_dish(salad, vegan, X).
```

### J) [Sheet a to K/j_animal_classification_system.pl](Sheet%20a%20to%20K/j_animal_classification_system.pl)

**Topic:** classification system (mammal/reptile/fish/bird)

Try:

```prolog
?- classify(dog, X).
?- classify(X, mammal).
?- bird(X), legs(X, L).
```

### K) [Sheet a to K/k_car_diagnosis_expert_system.pl](Sheet%20a%20to%20K/k_car_diagnosis_expert_system.pl)

**Topic:** car diagnosis expert system (symptom → problem → solution)

Try:

```prolog
?- problem(X), solution(X, Y).
```

## 5) আপনি নিজে কোড লিখতে শিখবেন কীভাবে (mini roadmap)

1. আগে ২–৩টা simple fact লিখুন → query করে দেখুন
2. তারপর ১টা rule লিখুন (facts থেকে new relation বের করুন)
3. এরপর variable দিয়ে general query লিখুন (`father(X, Y)`)
4. arithmetic দরকার হলে `is` + comparison ব্যবহার করুন
5. multiple solution আসলে backtracking বুঝুন; প্রয়োজন হলে cut (`!`) দিন
6. recursion শিখে factorial/fibonacci টাইপ সমস্যা করুন
7. শেষে expert system / recommendation / parser (DCG) দিয়ে “real” mini projects করুন
