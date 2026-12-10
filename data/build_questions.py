"""Question bank source. Run it to regenerate questions.json.

Each technical question lists the key points a strong answer covers. A key point
counts as covered when the answer mentions any of its keywords (or a close form).
"""
import json
from pathlib import Path


def Q(id, domain, level, question, points, model, follow=""):
    return {"id": id, "domain": domain, "level": level, "question": question,
            "key_points": [{"point": p, "keywords": k} for p, k in points],
            "model_answer": model, "follow_up": follow}


QUESTIONS = [
    # ---------------- Python ----------------
    Q("py-list-tuple", "python", "junior", "What is the difference between a list and a tuple in Python?",
      [("lists are mutable, tuples are immutable", ["mutable", "immutable", "can't change", "cannot change", "cannot be changed", "modify"]),
       ("tuples can be dict keys / hashable", ["hashable", "dictionary key", "dict key", "hash"]),
       ("syntax: [] vs ()", ["bracket", "parenthes", "[]", "()"]),
       ("tuples are lighter / faster", ["faster", "memory", "lighter", "performance"])],
      "A list is mutable: you can add, remove or change items. A tuple is immutable, so it is hashable when its items are, "
      "which lets it be a dictionary key or set member. Lists use [], tuples use (). Tuples use a bit less memory and signal fixed data, like coordinates.",
      "When would you return a tuple from a function?"),
    Q("py-decorator", "python", "mid", "What is a decorator in Python and when would you use one?",
      [("a function that takes a function and returns a new one", ["takes a function", "takes another function", "wraps", "wrapped", "wrapper", "returns a function", "higher-order", "higher order"]),
       ("adds behaviour without changing the original code", ["without changing", "without modifying", "without editing", "extend", "add behavio", "adding behavio", "adds behavio"]),
       ("@ syntax", ["@"]),
       ("examples: logging, timing, caching, auth", ["logging", "timing", "cache", "caching", "lru_cache", "authentication", "auth", "retry"])],
      "A decorator is a function that takes another function and returns a wrapped version, adding behaviour without editing the original. "
      "You apply it with @name above the def. Typical uses: logging, timing, caching (functools.lru_cache), retries and access checks.",
      "How do you keep the original function's name and docstring? (functools.wraps)"),
    Q("py-generator", "python", "mid", "What is a generator and why is it useful?",
      [("uses yield", ["yield"]),
       ("produces values lazily, one at a time", ["lazy", "lazily", "one at a time", "on demand", "on the fly"]),
       ("saves memory for large data", ["memory", "large", "big file", "stream"]),
       ("is an iterator / can be consumed once", ["iterator", "iterate", "next(", "once"])],
      "A generator is a function that uses yield to produce values one at a time, only when asked. It is an iterator, so you loop over it once. "
      "Because it never builds the whole sequence in memory, it suits large files and streams.",
      "What is the difference between a generator expression and a list comprehension?"),
    Q("py-gil", "python", "senior", "What is the GIL and how does it affect multithreading in Python?",
      [("global interpreter lock: one thread runs Python bytecode at a time", ["global interpreter lock", "one thread", "single thread", "bytecode"]),
       ("CPU-bound threads do not run in parallel", ["cpu-bound", "cpu bound", "parallel", "not truly"]),
       ("I/O-bound threads still help", ["i/o", "io-bound", "io bound", "network", "waiting"]),
       ("use multiprocessing / C extensions for CPU work", ["multiprocessing", "processes", "process pool", "numpy", "c extension"])],
      "The Global Interpreter Lock lets only one thread execute Python bytecode at a time in CPython. So threads do not speed up CPU-bound work, "
      "but they still help I/O-bound work like network calls, because the lock is released while waiting. For CPU work use multiprocessing or libraries that run in C, like NumPy.",
      "What changes with free-threaded Python builds?"),
    Q("py-copy", "python", "junior", "What is the difference between a shallow copy and a deep copy?",
      [("shallow copy copies the outer object only", ["outer", "top level", "top-level", "references", "same inner"]),
       ("deep copy copies nested objects recursively", ["recursive", "nested", "everything", "all levels"]),
       ("copy module: copy.copy / copy.deepcopy", ["copy.copy", "deepcopy", "copy module"]),
       ("changing nested items affects the shallow copy", ["affect", "change", "both"])],
      "A shallow copy creates a new outer object but keeps references to the same inner objects, so changing a nested list shows up in both. "
      "A deep copy recursively copies nested objects too. Use copy.copy and copy.deepcopy.",
      ""),
    # ---------------- Machine learning ----------------
    Q("ml-bias-variance", "machine-learning", "junior", "Explain the bias-variance trade-off.",
      [("bias: error from too-simple assumptions, underfitting", ["underfit", "too simple", "simple model", "high bias"]),
       ("variance: sensitivity to training data, overfitting", ["overfit", "sensitive", "high variance", "memoriz"]),
       ("reducing one often raises the other", ["trade", "balance", "increase", "sweet spot"]),
       ("controlled by complexity, regularization, more data", ["complexity", "regulariz", "more data", "cross-validation", "cross validation"])],
      "Bias is error from overly simple assumptions, which causes underfitting. Variance is error from being too sensitive to the training data, which causes overfitting. "
      "Making a model more complex lowers bias but raises variance, so you look for the balance, using regularization, more data and cross-validation to find it.",
      "How would you tell from learning curves which problem you have?"),
    Q("ml-overfitting", "machine-learning", "junior", "How do you detect and reduce overfitting?",
      [("gap between training and validation performance", ["validation", "training accuracy", "gap", "test set", "unseen"]),
       ("regularization", ["regulariz", "l1", "l2", "dropout", "penalty"]),
       ("more data / augmentation", ["more data", "augment"]),
       ("simpler model / early stopping / pruning", ["simpler", "early stopping", "prune", "pruning", "fewer features", "max_depth"]),
       ("cross-validation", ["cross-validation", "cross validation", "k-fold", "kfold"])],
      "You detect it when training scores are much better than validation or test scores. To reduce it: regularize (L1/L2, dropout), get more data or augment it, "
      "use a simpler model or early stopping, and check with cross-validation.",
      ""),
    Q("ml-precision-recall", "machine-learning", "mid", "What are precision and recall, and when do you prefer one over the other?",
      [("precision: of predicted positives, how many are correct", ["predicted positive", "false positive", "tp / (tp + fp)", "tp/(tp+fp)", "correct positive"]),
       ("recall: of actual positives, how many were found", ["actual positive", "false negative", "tp / (tp + fn)", "tp/(tp+fn)", "found", "sensitivity"]),
       ("prefer recall when missing positives is costly (e.g. disease)", ["disease", "cancer", "fraud", "medical", "missing"]),
       ("prefer precision when false alarms are costly (e.g. spam)", ["spam", "false alarm"]),
       ("F1 balances them / threshold", ["f1", "threshold", "harmonic"])],
      "Precision is TP / (TP + FP): of everything predicted positive, how much is right. Recall is TP / (TP + FN): of all real positives, how many you caught. "
      "Favour recall when a miss is costly, like disease screening or fraud. Favour precision when false alarms are costly, like spam filtering. F1 and the decision threshold balance the two.",
      "Why is accuracy misleading on imbalanced data?"),
    Q("ml-rf-vs-gb", "machine-learning", "mid", "Compare random forests and gradient boosting.",
      [("random forest: many trees trained independently (bagging) and averaged", ["bagging", "independent", "parallel", "average", "bootstrap"]),
       ("gradient boosting: trees built sequentially to fix previous errors", ["sequential", "residual", "previous errors", "one after another", "corrects"]),
       ("forests are robust and easy to tune; boosting often more accurate but needs tuning", ["tuning", "learning rate", "robust", "accurate"]),
       ("boosting can overfit more easily", ["overfit"])],
      "A random forest trains many deep trees independently on bootstrap samples (bagging) and averages them, which cuts variance and needs little tuning. "
      "Gradient boosting builds shallow trees one after another, each fitting the errors of the previous ones. It is often more accurate on tabular data, "
      "but it needs careful tuning (learning rate, depth, number of trees) and can overfit.",
      ""),
    Q("ml-data-leakage", "machine-learning", "senior", "What is data leakage and how do you prevent it?",
      [("information from outside the training data / from the target leaks into features", ["target", "future", "outside", "test data", "label"]),
       ("leads to over-optimistic scores that fail in production", ["optimistic", "too good", "production", "real world"]),
       ("fit preprocessing on training data only / pipelines", ["pipeline", "fit on train", "only on the training", "scaler"]),
       ("split by time / group when needed", ["time", "temporal", "group", "chronolog"])],
      "Leakage is when features carry information the model will not have at prediction time, like the target itself or future data, or when test data influences preprocessing. "
      "Scores look great but fail in production. Prevent it by fitting all preprocessing inside a pipeline on training data only, and by splitting by time or group when the data needs it.",
      ""),
    # ---------------- Deep learning ----------------
    Q("dl-backprop", "deep-learning", "junior", "How does backpropagation work?",
      [("forward pass computes predictions and loss", ["forward", "loss"]),
       ("chain rule computes gradients layer by layer backwards", ["chain rule", "gradient", "backward", "derivative"]),
       ("weights updated with gradient descent and a learning rate", ["gradient descent", "learning rate", "update", "optimizer"])],
      "In the forward pass the network makes predictions and computes the loss. Backpropagation then applies the chain rule backwards through the layers to get the gradient "
      "of the loss for every weight. An optimizer such as gradient descent updates each weight a small step against its gradient, scaled by the learning rate.",
      ""),
    Q("dl-vanishing", "deep-learning", "mid", "What is the vanishing gradient problem and how is it addressed?",
      [("gradients shrink as they flow back through many layers", ["shrink", "small", "vanish", "early layers", "deep"]),
       ("caused by saturating activations like sigmoid/tanh", ["sigmoid", "tanh", "saturat"]),
       ("fixes: ReLU, residual connections, normalization, good init", ["relu", "residual", "skip connection", "batch norm", "normaliz", "initializ", "lstm"])],
      "Gradients get multiplied by small numbers at each layer, so in deep networks they shrink towards zero and early layers barely learn. Saturating activations like sigmoid and tanh make it worse. "
      "Fixes include ReLU-family activations, residual (skip) connections, normalization layers, careful initialization, and gated units like LSTMs for sequences.",
      ""),
    Q("dl-cnn", "deep-learning", "junior", "Why do convolutional neural networks work well on images?",
      [("filters detect local patterns like edges", ["filter", "kernel", "local", "edge", "pattern"]),
       ("weight sharing means far fewer parameters", ["weight sharing", "shared", "fewer parameters", "parameters"]),
       ("translation invariance / pooling", ["translation", "invarian", "pooling", "position"]),
       ("deeper layers build hierarchical features", ["hierarch", "deeper layers", "complex features", "shapes"])],
      "Convolution filters slide over the image to detect local patterns like edges and textures. The same weights are shared across positions, so there are far fewer parameters than a dense layer, "
      "and a pattern is recognised wherever it appears. Pooling adds tolerance to small shifts, and stacked layers build a hierarchy from edges to parts to objects.",
      ""),
    Q("dl-dropout", "deep-learning", "junior", "What does dropout do?",
      [("randomly turns off neurons during training", ["random", "turn off", "drop", "zero", "deactivat"]),
       ("reduces overfitting / co-adaptation", ["overfit", "regulariz", "co-adapt", "rely"]),
       ("disabled at inference time", ["inference", "test time", "evaluation", "eval"])],
      "During training dropout randomly sets a fraction of activations to zero, so neurons cannot rely on specific partners. This acts as regularization and reduces overfitting. "
      "At inference it is turned off and the activations are scaled so their expected size stays the same.",
      ""),
    Q("dl-transfer", "deep-learning", "mid", "What is transfer learning and when would you use it?",
      [("reuse a model pretrained on a large dataset", ["pretrained", "pre-trained", "imagenet", "large dataset"]),
       ("fine-tune / replace the head on your task", ["fine-tun", "head", "last layer", "freeze"]),
       ("useful with little data / saves compute", ["little data", "little labelled data", "small dataset", "less data", "compute", "faster", "training time", "saves"])],
      "Transfer learning starts from a model pretrained on a large dataset, keeps its learned features, and adapts it to your task: replace the output head, freeze early layers, and fine-tune. "
      "It works well when you have little labelled data and saves a lot of training time.",
      ""),
    # ---------------- LLMs and GenAI ----------------
    Q("llm-rag", "llm", "junior", "What is retrieval-augmented generation (RAG) and why use it?",
      [("retrieve relevant documents for the question", ["retriev", "search", "relevant documents", "vector"]),
       ("put them in the prompt as context", ["context", "prompt", "augment"]),
       ("reduces hallucination / grounds answers in your data", ["hallucinat", "ground", "your data", "private data", "up to date", "up-to-date"]),
       ("no need to retrain the model", ["retrain", "fine-tun", "without training"])],
      "RAG first retrieves the documents most relevant to a question, usually by vector search over embeddings, then puts them in the prompt so the model answers from that context. "
      "It grounds answers in your own, current data and reduces hallucination, without retraining the model.",
      "How would you choose the chunk size?"),
    Q("llm-embeddings", "llm", "junior", "What are embeddings?",
      [("vectors that represent meaning", ["vector", "numbers", "dense"]),
       ("similar meaning means close vectors", ["similar", "close", "distance", "cosine"]),
       ("used for search, clustering, RAG", ["search", "cluster", "rag", "recommend", "retriev"])],
      "Embeddings are dense vectors that represent the meaning of text (or images). Texts with similar meaning get vectors that are close, for example by cosine similarity, "
      "which powers semantic search, clustering, recommendations and the retrieval step in RAG.",
      ""),
    Q("llm-hallucination", "llm", "mid", "How do you reduce hallucinations in an LLM application?",
      [("ground answers with retrieval / provide sources", ["rag", "retriev", "ground", "source", "context"]),
       ("instruct the model to say it does not know", ["don't know", "do not know", "does not know", "i don't know", "admit", "refuse", "not sure"]),
       ("lower temperature / constrain output", ["temperature", "structured", "json", "constrain"]),
       ("evaluate and test with known questions", ["evaluat", "test", "benchmark", "check"]),
       ("cite / verify claims", ["cite", "citation", "verify"])],
      "Ground the model in retrieved context and ask it to cite sources; tell it to say it does not know when the context lacks the answer; lower the temperature and constrain the output format; "
      "and build an evaluation set of known questions to measure hallucination rate as you change prompts or retrieval.",
      ""),
    Q("llm-finetune-vs-rag", "llm", "mid", "When would you fine-tune an LLM instead of using RAG?",
      [("RAG for knowledge that changes / facts", ["knowledge", "facts", "changes", "up to date", "documents"]),
       ("fine-tune for style, format, behaviour or a narrow task", ["style", "format", "tone", "behavio", "narrow task", "specific task"]),
       ("fine-tuning costs data and compute; LoRA makes it cheaper", ["cost", "data", "compute", "lora", "peft"]),
       ("they can be combined", ["combine", "both"])],
      "Use RAG when the model needs knowledge, especially facts that change, because you only update documents. Fine-tune when you need a consistent style, output format or behaviour on a narrow task. "
      "Fine-tuning needs labelled data and compute, which LoRA/PEFT reduces, and the two can be combined.",
      ""),
    Q("llm-agents", "llm", "senior", "What is an AI agent, and what makes agents hard to put in production?",
      [("LLM that plans and calls tools in a loop", ["tool", "function calling", "loop", "plan", "action"]),
       ("errors compound over many steps", ["compound", "many steps", "errors", "unreliable"]),
       ("needs guardrails / human approval", ["guardrail", "approval", "human", "permission"]),
       ("cost and latency", ["cost", "latency", "slow"]),
       ("evaluation and observability", ["evaluat", "observab", "logging", "tracing", "monitor"])],
      "An agent is an LLM that decides what to do next, calls tools (APIs, search, code) and loops until the task is done. In production, small errors compound across steps, "
      "so you need guardrails, human approval for risky actions, cost and latency limits, and strong evaluation, logging and tracing to see what it did.",
      ""),
    # ---------------- SQL ----------------
    Q("sql-joins", "sql", "junior", "Explain INNER JOIN vs LEFT JOIN.",
      [("inner join keeps only matching rows", ["only matching", "both tables", "match in both", "intersection"]),
       ("left join keeps all rows from the left table", ["all rows from the left", "all left", "left table", "every row"]),
       ("non-matches get NULL", ["null"])],
      "INNER JOIN returns only rows that have a match in both tables. LEFT JOIN returns every row from the left table, with matching right-table columns, and NULLs where there is no match.",
      ""),
    Q("sql-where-having", "sql", "junior", "What is the difference between WHERE and HAVING?",
      [("WHERE filters rows before grouping", ["before", "rows", "individual"]),
       ("HAVING filters groups after GROUP BY", ["after", "group", "aggregat"]),
       ("HAVING can use aggregates like COUNT/SUM", ["count", "sum", "avg", "aggregate"])],
      "WHERE filters individual rows before grouping. HAVING filters the groups after GROUP BY, so it can use aggregates such as COUNT(*) > 5 or SUM(amount) > 1000.",
      ""),
    Q("sql-index", "sql", "mid", "What is an index and what is its trade-off?",
      [("data structure (e.g. B-tree) for fast lookups", ["b-tree", "btree", "fast", "lookup", "search", "speed"]),
       ("slows down writes / uses storage", ["insert", "update", "write", "slower", "storage", "space"]),
       ("index columns used in WHERE / JOIN / ORDER BY", ["where", "join", "order by", "filter"])],
      "An index is an extra data structure, usually a B-tree, that lets the database find rows without scanning the whole table. It speeds up reads on columns used in WHERE, JOIN and ORDER BY, "
      "but every insert and update must maintain it, so writes get slower and it takes storage.",
      ""),
    Q("sql-window", "sql", "senior", "What are window functions? Give an example.",
      [("compute across related rows without collapsing them", ["without collapsing", "keep rows", "each row", "not collapse", "across rows"]),
       ("OVER (PARTITION BY ... ORDER BY ...)", ["over", "partition by"]),
       ("examples: ROW_NUMBER, RANK, running total, LAG", ["row_number", "rank", "running total", "lag", "lead", "moving average"])],
      "Window functions compute a value across a set of related rows while keeping each row, unlike GROUP BY. They use OVER (PARTITION BY ... ORDER BY ...). "
      "Example: ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY created_at DESC) to get each customer's latest order, or SUM(amount) OVER (ORDER BY day) for a running total.",
      ""),
    Q("sql-normalization", "sql", "mid", "What is database normalization?",
      [("organize tables to reduce redundancy", ["redundan", "duplicat"]),
       ("avoid update / insert / delete anomalies", ["anomal", "inconsisten", "integrity"]),
       ("normal forms 1NF, 2NF, 3NF", ["1nf", "2nf", "3nf", "normal form"]),
       ("sometimes denormalize for read speed", ["denormaliz", "performance", "read"])],
      "Normalization splits data into related tables so each fact is stored once. That removes duplication and the update, insert and delete anomalies it causes. "
      "It follows normal forms (1NF, 2NF, 3NF). Analytics systems sometimes denormalize on purpose for faster reads.",
      ""),
    # ---------------- Behavioral ----------------
    Q("bh-challenge", "behavioral", "any", "Tell me about a difficult technical problem you solved.", [], "", "What would you do differently now?"),
    Q("bh-conflict", "behavioral", "any", "Tell me about a time you disagreed with a teammate. What happened?", [], "", ""),
    Q("bh-failure", "behavioral", "any", "Describe a project that did not go as planned. What did you learn?", [], "", ""),
    Q("bh-learn-fast", "behavioral", "any", "Tell me about a time you had to learn a new technology quickly.", [], "", ""),
    Q("bh-deadline", "behavioral", "any", "Tell me about a time you worked under a tight deadline.", [], "", ""),
]

if __name__ == "__main__":
    ids = [q["id"] for q in QUESTIONS]
    assert len(ids) == len(set(ids))
    out = Path(__file__).with_name("questions.json")
    out.write_text(json.dumps(QUESTIONS, indent=1, ensure_ascii=False))
    print(len(QUESTIONS), "questions ->", out)
