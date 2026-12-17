# English articles for andrevanwijngaarden.com/en/articles/.
# "nl_slug" links each one to its Dutch original (hreflang + language switch).
# Same rules as the Dutch: numbers only from the brief's safe list, client anonymous.

ARTICLES_EN = [
    {
        "slug": "how-fast-reply-customer-question",
        "nl_slug": "hoe-snel-reageren-op-klantvraag",
        "date": "2026-12-17", "date_label": "17 December 2026", "minutes": 4,
        "title": "How fast should you reply to a customer question? | André van Wijngaarden",
        "desc": "The first reply matters more than the perfect reply. How a small company went from hours to about 5 minutes, and how you can start tomorrow.",
        "h1": "How fast should you reply to a customer question?",
        "teaser": "The first reply matters more than the perfect reply. How a small company went from hours to about 5 minutes.",
        "short": "Within fifteen minutes, during working hours. Not with the complete answer, but with a personal first message. The full answer can come later, as long as the customer knows when.",
        "cta_pkg": "quickscan",
        "related": ["answer-customer-questions-automatically"],
        "cta_title": "Do you know how fast you really reply?",
        "cta_text": "In an AI Quick Scan we look at your recent customer messages and reply times together. You get the 3 most useful first steps in writing.",
        "html": """<p>May 2026. A Dutch home battery company with a good team. And still, a customer who asked a question typically waited 4 to 11 hours for a first reply.</p>
<p>Nobody was lazy. Questions came in by email, WhatsApp and the web form, in between quotes and installations. Everyone assumed someone else had picked it up. Sound familiar?</p>
<p>By December that wait was around 5 minutes. What happened in between is less exciting than you'd think.</p>

<h2>The first reply matters more than the perfect reply</h2>
<p>A customer who asks a question mostly wants to know they've been heard. If they hear within fifteen minutes "good question, I'll look into it and call you this afternoon", they wait patiently. If they hear nothing for a day, they keep looking. Maybe at your competitor.</p>
<p>That's the hospitality lesson I take everywhere. A guest who has to wait a moment is fine. A guest who feels nobody sees them is not.</p>

<h2>What we changed</h2>
<h3>1. One simple agreement</h3>
<p>Everyone who writes in gets a personal answer within 15 minutes. Don't know the answer yet? Then first a short note that you're on it, and when they'll hear back.</p>
<h3>2. AI doing the groundwork</h3>
<p>Nine AI agents, each with its own job. Think of sorting the inbox, preparing a draft reply, or reminding people who needs a follow-up. Live in about four weeks.</p>
<h3>3. A person presses send</h3>
<p>Where needed, someone on the team approves the draft before it reaches the customer. So nobody has to worry about the AI saying something odd. How the AI learns to sound like the team, you can read in <a href="/en/articles/answer-customer-questions-automatically/">answering customer questions without sounding like a robot</a>.</p>
<p>The result: the share of customers who got a late reply or none went from 44.7% to 21.3%. To be fair, fewer leads came in over the same period. The biggest change was in the team's habits, not in the software.</p>

<h2>How fast is fast enough?</h2>
<p>My rules of thumb for a small business:</p>
<ul>
<li><strong>Within 15 minutes during working hours:</strong> a personal first reply.</li>
<li><strong>Same day:</strong> the full answer, or a concrete moment when it will come.</li>
<li><strong>Outside working hours:</strong> say honestly when you'll be back. An automatic message with a real time beats silence.</li>
</ul>

<h2>How to start tomorrow</h2>
<p><strong>Measure it first.</strong> Take your last 20 customer questions and write down how long the first reply took. It's often worse than you think.</p>
<p><strong>Make the agreement.</strong> Fifteen minutes, during working hours. Agree who watches the inbox when.</p>
<p><strong>Prepare a first reply.</strong> For example:</p>
<blockquote>Hi Sarah, thanks for your question. I'll look into it and get back to you before 4 pm. Cheers, Mark</blockquote>
<p>Short, personal, with a time. After that you can see where AI can take over the groundwork.</p>
<p>How long does a customer wait for a first reply at your company right now? Do you actually know, or are you guessing?</p>""",
    },
    {
        "slug": "answer-customer-questions-automatically",
        "nl_slug": "klantvragen-automatisch-beantwoorden",
        "date": "2026-12-17", "date_label": "17 December 2026", "minutes": 4,
        "title": "Answer customer questions automatically without sounding like a robot | André van Wijngaarden",
        "desc": "AI replies often sound polite but empty. How to teach AI to write like your own team: every correction becomes a writing rule.",
        "h1": "How to answer customer questions automatically without sounding like a robot",
        "teaser": "AI replies often sound polite but empty. How to teach AI to write like your own team.",
        "short": "Let AI write the draft, not the last word. And teach it your tone: every time your team edits a draft, that becomes a writing rule for next time.",
        "cta_pkg": "setup",
        "related": ["how-fast-reply-customer-question"],
        "cta_title": "Want AI that sounds like your team?",
        "cta_text": "I set up AI that drafts replies in your company's tone, connected to the tools you already use. Your team approves everything until they trust it.",
        "html": """<p>The first drafts were correct. Prices were right, the schedule was right. And still the team said: this doesn't sound like us.</p>
<p>Too cheesy. Too American. Too much "we fully understand your concerns".</p>
<p>I think this is the biggest reason small businesses give up on AI. Not because it's wrong, but because it doesn't sound like them.</p>

<h2>Why AI sounds like a robot</h2>
<p>Standard AI writes like the average of the internet. Polite, careful, full of filler. It likes to promise things ("we'll do everything we can") and says very little. A customer reads that and knows: nobody's really there.</p>
<p>A good employee writes differently. Shorter. With the customer's first name. With a concrete suggestion. And sometimes a joke, when it fits.</p>

<h2>What I did: a learning loop</h2>
<p>At a Dutch home battery company we built something simple. Every time someone on the team approves, edits or rejects a draft, that becomes a written lesson. All the AI agents read those lessons before they write the next draft.</p>
<p>In three days, from 14 to 16 December 2026, there were 75 of them. A few examples of the kind of rules in there:</p>
<ul>
<li>A bit more direct. A bit more Dutch. We are not in the US.</li>
<li>Never promise more than you know for sure.</li>
<li>On a price objection: show what it delivers. Don't give a discount.</li>
</ul>
<p>Those lessons are now the writing guide for every agent. The AI no longer sounds like "the system", but like the company.</p>

<h2>The difference, in one example</h2>
<p><em>Example.</em> A customer writes: "We got your quote last week. Is it true installation can't happen until March? That's quite late for us."</p>
<blockquote><strong>Standard AI:</strong> Dear customer, thank you for your message. We fully understand your concerns and strive to serve all our customers as quickly as possible. Unfortunately we are bound by our schedule.</blockquote>
<blockquote><strong>In your own voice:</strong> Hi Sarah, good question. March is the first open slot right now, but things do free up. Shall I put you on the list for February? I'll call you as soon as there's room. Cheers, Mark</blockquote>
<p>Both correct. But which customer books?</p>

<h2>How to start yourself</h2>
<p><strong>1. Collect 10 messages you like.</strong> Replies from you or your team that you're proud of. That's your tone.</p>
<p><strong>2. Write down 5 rules.</strong> First name or not? How long may a message be? What do you never promise?</p>
<p><strong>3. Let AI write drafts, and approve them yourself.</strong> Every time you change something, write down why. That becomes rule 6, 7, 8.</p>
<p><strong>4. After two weeks, read your rules back.</strong> You'll see the draft is right the first time more and more often.</p>
<p>Speed matters too: read <a href="/en/articles/how-fast-reply-customer-question/">how fast you should reply to a customer question</a>.</p>
<p>Which line in your customer emails would a robot never come up with?</p>""",
    },
]
