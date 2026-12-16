# English copy for /consulting/. Same intent as the Dutch, written for international SMEs.

FAQ_SOFTWARE = ("Do we need new software?",
                "Usually not. I work with what you already use as much as possible: your mailbox, your CRM, WhatsApp, your web forms. If something extra is needed, I explain what it is and what it costs first.")
FAQ_DATA = ("Is our customer data safe?",
            "I explain in plain language where your data goes and which tools touch it. We decide together what the AI actually needs, and the rest stays out. Your team approves messages before they reach customers.")
FAQ_TIME = ("How much time does my team need?",
            "Not much. A few conversations and some examples of customer messages. I plan in half days, so it fits around your work.")
FAQ_DEV = ("Are you a developer?",
           "No, and that's the point. I come from service and sales. I set up AI with existing tools and translate it to how your team works. If you really need a developer, I'll tell you.")

EN = {
    "base": "/en/",
    "slugs": {"quickscan": "services/ai-quick-scan", "audit": "services/customer-response-audit", "setup": "services/ai-customer-service-setup",
              "training": "services/ai-team-training", "about": "about", "cases": "cases"},
    "brand_sub": "part of",
    "service_name": "André van Wijngaarden · AI for customer service and lead follow-up",
    "nav": {"services": "Services", "cases": "Cases", "about": "About"},
    "anchor_services": "services",
    "cta": "Book a free intro call",
    "cta_short": "Free intro call",
    "mail_subject": "Intro call",
    "footer": {"home": "Home", "holding": "Andaluma family holding", "part": "André van Wijngaarden is part of Andaluma OÜ, the family holding of André &amp; Daniella."},
    "pkg_label": "Service",
    "final": {"title": "What are your customers waiting for?",
              "text": "Tell me in a 30-minute intro call. Always free, and you're not committing to anything."},
    "labels": {"price": "Price", "time": "Time", "where": "Where", "where_v": "Remote, by video",
               "langs": "Language", "langs_v": "English, Dutch or Spanish",
               "vat": "Fixed price, excluding VAT. The intro call before is always free.",
               "for": "Who it's for", "get": "What you get", "how": "How it goes", "outcome": "What you end up with",
               "faq": "Questions people ask"},

    "home": {
        "title": "AI for customer service and lead follow-up | André van Wijngaarden",
        "desc": "I help small and medium-sized companies answer customers faster and follow up on every lead, with AI that sounds like your team. Book a free intro call.",
        "hi": "Hi, I'm André.", "hi_sub": "AI &amp; customer contact · part of Andaluma",
        "eyebrow": "",
        "h1": "The bridge between technology <em>and people.</em>",
        "lead": "I help small and medium-sized companies answer customers faster and follow up on every lead. With AI that sounds like your own team, and a team that knows how to use it.",
        "cta2": "See the services",
        "cta_note": "30 minutes, free. In English, Dutch or Spanish.",
        "proof_label": "At a Dutch home battery company",
        "proof_big": "From hours to <em>about 5 minutes</em>",
        "proof_text": "That's how long customers typically waited for a first reply. Nine AI agents, live in about four weeks.",
        "pains_eyebrow": "Sound familiar?",
        "pains_title": "Strong with customers. Less at home with software?",
        "pains": ["We get so many questions that some people wait a day for an answer.",
                  "Quotes go out, and then the customer never hears from you again.",
                  "We tried ChatGPT, but it sounded nothing like us.",
                  "I don't want a big IT project. I just want it to work."],
        "pains_after": "That's what I help with. No big IT project, no jargon. Something that works, and a team that gets it.",
        "steps_eyebrow": "How it works",
        "steps_title": "Three steps, in plain language",
        "steps": [("Intro call", "30 minutes, free. You tell me where customers wait or leads go cold. I'll tell you honestly if I can help."),
                  ("Set up and connect", "I set up AI that drafts replies and reminds you to follow up on leads. Connected to what you already use: mailbox, CRM, WhatsApp, web forms."),
                  ("Train your team", "Training on your own work, in your own language. Your team approves everything first, until they trust it and it runs by itself.")],
        "proof_eyebrow": "A real example",
        "proof_title": "From hours to about 5 minutes",
        "stats": [("9 AI agents", "each with one job, live in about four weeks"),
                  ("44.7% → 21.3%", "customers who got a late reply or none, before and after"),
                  ("75 writing rules", "in 3 days, learned from the team's own corrections. That's how the AI sounds like the company.")],
        "proof_fine": "At a Dutch home battery company, autumn 2026. From May to September customers typically waited 4 to 11 hours for a first reply (monthly median), and about 5 minutes in December. Fewer leads came in over the same period too. The biggest change was in how the team responds.",
        "proof_link": "Read the cases",
        "pkg_eyebrow": "Services",
        "pkg_title": "Start small, or do it all at once",
        "pkg_lead": "Fixed prices, in half days, remote. You know what you're getting before you start.",
        "fit": [("Not sure where to start?", "Begin with the AI Quick Scan."),
                ("Want numbers first?", "Choose the customer response audit."),
                ("Want to get it right in one go?", "Then the set-up is the right step."),
                ("Have the tools, but nobody uses them?", "Then the training fits.")],
        "pricing_note": "All prices are fixed, excluding VAT. I work in half days, remote, in short projects. The intro call is always free.",
        "about_eyebrow": "About me",
        "about_title": "Not a programmer. A people person.",
        "about": ["I come from hospitality. There I trained teams in excellent service: warm and relaxed, never stiff. That's how we grew sales.",
                  "Later I grew a retail business in Peru to 35 staff, five stores and an online shop. Now I bring that same service mindset to AI. I understand your employees and your customers, and find the AI approach that suits both."],
        "about_link": "More about me",
        "anda_eyebrow": "Part of Andaluma",
        "anda_title": "A family business, not an agency",
        "anda_text": ["Andaluma is the family holding of Daniella and me. The name comes from the four of us: <strong>An</strong>dré, <strong>Da</strong>niella, <strong>Lu</strong>ka and <strong>Ma</strong>ia. One company that carries and invoices our projects, while we travel the world with our two kids.",
                      "Daniella is a graphic and editorial designer. Need a guide, catalogue or handbook next to the AI work? Then we do it together. One contact, one invoice."],
        "anda_names": "André · Daniella · Luka · Maia",
        "anda_link": "Visit Andaluma",
        "trust": ["Top Rated on Upwork", "100% Job Success", "English · Dutch · Spanish",
                  "Your team approves everything before it reaches customers", "Fixed prices, not hourly"],
    },

    "packages": [
        {"key": "quickscan", "accent": "var(--amber)", "price": "€240", "price_from": 240, "price_to": 240,
         "time": "1 half day", "time_long": "1 half day",
         "name": "AI Quick Scan for customer contact",
         "card": "Half a day to find out where AI really helps your customer service and follow-up.",
         "title": "AI Quick Scan for customer contact | fixed price €240",
         "desc": "In half a day you'll know where AI really helps your customer service and follow-up, and what to skip. Clear advice in plain language.",
         "h1": "AI Quick Scan for customer contact",
         "lead": "In half a day you'll know where AI really helps your customer service and follow-up. And what to skip.",
         "for_title": "For owners who want to know where to start",
         "quotes": ["Everyone says we should do something with AI. But what, and where do I start?",
                    "I'm afraid it will cost a lot and nobody will use it.",
                    "I need someone who can explain it in normal language."],
         "includes": ["A 2-hour video session. We look at how customer questions and leads come in today.",
                      "A quick check of 10 to 20 recent customer messages and how fast they were answered.",
                      "A short written summary: the 3 most useful first steps, what they cost, and what to skip."],
         "how": [("Free intro call", "30 minutes to see if the scan fits."),
                 ("2-hour video session", "You show me how it works today. I mostly ask questions."),
                 ("Summary", "You get the advice in writing, in plain language.")],
         "outcome": "A clear answer to “where do we start?”. And an honest yes or no on whether a bigger project makes sense.",
         "notes": ["Book the full set-up within 30 days and the €240 comes off the price."],
         "faq": [FAQ_TIME, FAQ_SOFTWARE, FAQ_DATA,
                 ("What if AI turns out not to be for us?", "Then you'll hear that too. Sometimes a better team agreement or a simple template is enough. If so, that's what the advice says.")]},

        {"key": "audit", "accent": "var(--teal)", "price": "€720–960", "price_from": 720, "price_to": 960,
         "time": "3–4 half days", "time_long": "3 to 4 half days",
         "name": "Customer response audit and plan",
         "card": "I measure how fast you really reply and how many leads go cold. Then a clear plan.",
         "title": "Customer response audit: how fast do you really reply?",
         "desc": "I measure your reply times and missed leads and write a clear plan to reply faster and more personally. Fixed price, 3-4 half days.",
         "h1": "Customer response audit and plan",
         "lead": "How fast do you really reply? I measure it, and write a clear plan to reply faster and more personally.",
         "for_title": "For companies that want numbers first",
         "quotes": ["We get so many questions that some people wait a day.",
                    "Follow-up depends on whoever remembers it.",
                    "I want to know how things are now before I decide anything."],
         "includes": ["I measure first reply times and missed replies over the past months, from your mailbox, CRM or WhatsApp exports.",
                      "I read a sample of conversations: how do they sound, and where do customers drop off?",
                      "Short conversations with 2 or 3 people on your team.",
                      "A written plan with priorities, which AI set-up fits you, and a fixed price for the set-up."],
         "how": [("Free intro call", "We agree on what data I need."),
                 ("Measure and read", "I work from exports, not inside your systems."),
                 ("Talk to your team", "Short and practical. How does it really go?"),
                 ("Plan and review", "We go through the plan together.")],
         "outcome": "A baseline: how fast you reply now and how many leads get no follow-up. And a step-by-step plan your team understands.",
         "faq": [FAQ_DATA, FAQ_TIME,
                 ("Do we have to book the set-up with you afterwards?", "No. The plan is yours. Do it yourself, with someone else, or with me."),
                 FAQ_SOFTWARE]},

        {"key": "setup", "accent": "var(--coral)", "price": "€2,880–4,800", "price_from": 2880, "price_to": 4800,
         "time": "6–10 weeks", "time_long": "12 to 20 half days, over 6 to 10 weeks",
         "name": "AI customer service and follow-up set-up",
         "card": "The full set-up: AI agents that draft replies and follow up on leads, and a team that uses them.",
         "title": "AI customer service and lead follow-up, set up for you",
         "desc": "AI agents that draft replies and follow up on leads, connected to your own tools, and a team that knows how to use them. Fixed price.",
         "h1": "AI for customer service and lead follow-up, set up and trained",
         "lead": "A small team of AI agents that drafts replies and reminds people who to follow up with. Connected to your own tools, in your own team's voice.",
         "for_title": "For companies ready to change how they work",
         "quotes": ["Quotes go out, and then the customer never hears from you again.",
                    "We tried ChatGPT, but it sounded nothing like us.",
                    "I don't want a big IT project. I just want it to work."],
         "includes": ["A small team of AI agents with clear roles. For example: sorting the inbox, drafting replies, reminding who needs a follow-up, chasing quotes. Built with tools like Claude, Grok and Cloudflare.",
                      "Connected to what you already use: mailbox, CRM, WhatsApp, web forms. Without a developer where possible.",
                      "A voice guide so replies sound like you. It gets better with every correction your team makes.",
                      "Approval first: your team checks drafts before anything goes out. Until they trust it.",
                      "Hands-on training for your team in their own language, plus a one-page manual.",
                      "Before and after measurement: how fast you reply, and how many leads go cold."],
         "how": [("Plan and set-up", "We choose the jobs and connections together. First milestone."),
                 ("Live, with approval", "The agents run alongside your team, who approve and correct. Second milestone."),
                 ("Handover and training", "Your team runs it. We measure the difference. Third milestone.")],
         "outcome": "Faster first replies, fewer forgotten leads, and a team that uses the system on its own. At a Dutch home battery company the typical first reply went from hours to about five minutes.",
         "notes": ["Paid in 3 milestones. Part of the fee can be linked to an agreed, measurable result, like first reply time. We discuss that per client.",
                   "Aftercare (optional): 2 half days a month for check-ins, tuning the voice and small changes. €480 a month, cancel monthly, 3 months at most."],
         "faq": [("What if the AI says something wrong?", "That's why your team approves everything at the start. Every correction becomes a lesson the agents use next time. Only when you trust it does more run on its own."),
                 FAQ_SOFTWARE, FAQ_DATA, FAQ_DEV,
                 ("Why half days?", "It fits around your work, and leaves time to test between sessions. It also keeps projects short.")]},

        {"key": "training", "accent": "var(--berry)", "price": "€480–960", "price_from": 480, "price_to": 960,
         "time": "2–4 half days", "time_long": "2 to 4 half days",
         "name": "AI training for your team",
         "card": "A practical workshop on your team's own work. Also for teams that aren't technical.",
         "title": "AI training for your team, practical and in plain language",
         "desc": "A practical AI workshop on your own work: customer questions, follow-up, summaries. For less technical teams too. EN, NL or ES.",
         "h1": "AI training for your team",
         "lead": "A practical workshop on your team's own work. For teams that already have the tools but don't use them well yet.",
         "for_title": "For teams that have AI but don't really use it",
         "quotes": ["We have the tools, but nobody really uses them.",
                    "My team is good with customers, not with software.",
                    "I need someone who can explain it in normal language."],
         "includes": ["A practical workshop on your real work: answering customers, writing follow-ups, summarising.",
                      "A sheet of prompts and templates in your company's tone.",
                      "A follow-up session after two weeks to fix what didn't stick."],
         "how": [("Free intro call", "Which tools do you have, and where's the doubt?"),
                 ("Workshop", "With your own examples, not the tool as the starting point."),
                 ("Follow-up after 2 weeks", "What works, what doesn't, and what we adjust.")],
         "outcome": "A team that saves time on customer messages, and feels comfortable with AI instead of nervous about it.",
         "faq": [("Which tools do you work with?", "Whatever you already have. ChatGPT, Claude, Copilot or the AI in your CRM. It's about the way of working, not the tool."),
                 ("Is this for older or less technical teams too?", "Especially. We start from your own work, not the technology. No jargon."),
                 ("Which language is the training in?", "English, Dutch or Spanish."),
                 FAQ_DATA]},
    ],

    "about": {
        "title": "About André: the bridge between technology and people",
        "desc": "Hospitality background, people person, not a programmer. I match your team and your customers with the right AI approach.",
        "eyebrow": "About me",
        "h1": "I sit between technology and people.",
        "lead": "A lot of AI is clever on paper but feels cold to customers. Or it gets explained in a way nobody on the team understands. That's where I come in.",
        "html": """<figure class="side-photo"><img src="/img/andre-island.jpg" width="566" height="710" alt="André on a hill above the sea" loading="lazy" /><figcaption>Somewhere on the road, with the family.</figcaption></figure>
<p>I'm André van Wijngaarden. I help small and medium-sized companies with AI for customer service and sales follow-up. Often these are teams that are great at their work, but not very technical.</p>
<p>I look at where customers wait and where leads go cold. I set up AI that drafts replies and reminds people who to follow up with. I connect it to the tools you already use, and I train your team in plain language until it runs smoothly. Short projects of a few months, in half days, so it fits around your business.</p>
<h2>Why hospitality matters</h2>
<p>My background is hospitality. Every team I worked with, I trained in service that is excellent but warm and relaxed. Never stiff. That's how we grew sales.</p>
<p>I bring the same attitude to AI. A good reply isn't just correct. It sounds like someone who wants to help. That goes for your team, and so for the AI that writes alongside them.</p>
<h2>What I did before</h2>
<ul class="tl">
<li><strong>Hospitality, in several countries</strong>Training teams in warm, relaxed service.</li>
<li><strong>Samsung New Zealand</strong>Ran operations during a nationwide recall.</li>
<li><strong>Retail in Peru</strong>Grew a retail business to 35 staff, five stores and an online shop. We used our sales history to forecast demand, so purchasing was right.</li>
<li><strong>Stationery and gifts</strong>Two businesses that together did over $2M in sales.</li>
<li><strong>AI agents at a Dutch home battery company</strong>Nine AI agents in about four weeks. The typical first reply went from hours to about five minutes.</li>
</ul>
<h2>How I work</h2>
<p>In half days, remote, never full-time. Short projects at a fixed price. Plain language. And I'm not a programmer. I work with existing tools like Claude, Grok and Cloudflare, and if you really need a developer, I'll say so.</p>
<p>Native Dutch, fluent in English and Spanish. Top Rated on Upwork, with 100% Job Success.</p>
<p>Next to the AI work, I enjoy thinking along on the business itself: the offer, the customer journey, partners and new ways to win customers.</p>
<p>I work from <a href="https://andaluma.com">Andaluma</a>, the family holding of Daniella and me. She's a graphic and editorial designer. Sometimes a project needs both of us.</p>""",
    },

    "cases": {
        "title": "Cases: AI in customer service, with real numbers",
        "desc": "What I did and what it delivered, honestly and with sources. For example: first reply from hours to about 5 minutes.",
        "eyebrow": "Cases",
        "h1": "What I did, and what it delivered",
        "lead": "Real numbers, with the context that goes with them. Clients stay anonymous until they say their name can be used.",
        "html": """<article class="case">
<span class="case-tag">Dutch home battery company · 2026</span>
<h2>From hours to about five minutes</h2>
<h3>The problem</h3>
<p>Customers waited hours for a first reply. From May to September 2026 the monthly median first reply was between 231 and 677 minutes. 44.7% of enquiries got a slow reply or none.</p>
<h3>What I did</h3>
<p>I split the work over 9 AI agents, each with its own job, with approval steps. Live in about four weeks, from 21 October to 18 November 2026. We also added a rule: everyone who writes in gets a personal answer within 15 minutes. If needed, first a short note that we're on it.</p>
<h3>The result</h3>
<div class="stats">
<div class="stat"><div class="stat-big">~5 min</div><div class="stat-text">median first reply in December (5.4 minutes so far)</div></div>
<div class="stat"><div class="stat-big">21.3%</div><div class="stat-text">slow or no reply, down from 44.7%</div></div>
<div class="stat"><div class="stat-big">762</div><div class="stat-text">customer and supplier messages logged in just over three weeks</div></div>
</div>
<p><em>To be fair:</em> fewer leads came in over the same period. What changed most is how the team responds. Not that sales went up.</p>
</article>

<article class="case">
<span class="case-tag">Same company · December 2026</span>
<h2>Teaching AI to sound like the team</h2>
<h3>The problem</h3>
<p>The AI's replies were correct, but sounded transactional. Too cheesy, or too American.</p>
<h3>What I did</h3>
<p>A learning loop. Every approval, edit or rejection becomes a written lesson, and all agents read those lessons before writing the next draft. Plus a few clear rules. For example: never over-promise, and answer a price objection with value instead of a discount.</p>
<h3>The result</h3>
<div class="stats">
<div class="stat"><div class="stat-big">75 lessons</div><div class="stat-text">on tone and style, logged in 3 days (14 to 16 December 2026)</div></div>
</div>
<p>Those lessons are now the writing guide for every agent. A bit more direct, a bit more Dutch.</p>
</article>""",
    },
}
