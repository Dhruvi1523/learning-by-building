import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

text = """
Global markets fell sharply today after the Federal Reserve announced a 0.5% interest rate increase, a move that surprised many investors and triggered a broad selloff across major indexes. The S&P 500 dropped 2.3% during trading, while the Dow Jones Industrial Average fell nearly 1.8% and the Nasdaq posted even steeper losses as technology shares weakened. Analysts said the reaction reflected concern that higher borrowing costs could slow economic growth and reduce corporate profits in the months ahead.

The rate hike was introduced as part of the Federal Reserve’s effort to control inflation, which has remained stubbornly above target despite signs of cooling in some parts of the economy. Policymakers pointed to strong consumer spending, persistent wage growth, and elevated service-sector prices as reasons for acting more aggressively than many traders expected. While some investors had already priced in a modest increase, the larger-than-expected move caught the market off guard and immediately changed sentiment.

Technology stocks were among the hardest hit during the session. Apple fell 3.1%, Microsoft declined 2.8%, and Google lost 2.5%, as investors moved away from growth-oriented companies that tend to be more sensitive to interest rate changes. Higher rates can raise the cost of future borrowing and reduce the present value of expected earnings, which often puts pressure on valuations for tech companies. Semiconductor and software names also moved lower, showing that the selloff was not limited to just a few large-cap stocks.

Bond yields moved higher after the announcement, and the U.S. dollar strengthened slightly against other major currencies. Traders interpreted this as a sign that investors were shifting capital toward safer assets and adjusting expectations for more restrictive monetary policy. Market participants also noted that borrowing costs for businesses and consumers could rise further if the Fed continues tightening. That possibility adds more uncertainty to sectors already dealing with slower demand and tighter financing conditions.

Not every sector reacted negatively. Energy stocks were one of the few bright spots, rising 1.2% on the day as oil prices climbed to $85 per barrel. Higher oil prices tend to benefit producers and related companies, especially when broader market sentiment is weak. Financial stocks also performed relatively better than the overall market, since rising interest rates can sometimes improve lending margins for banks. Even so, gains in those areas were not enough to offset the broad weakness elsewhere in the market.

Economists said the market reaction was consistent with a classic “risk-off” move, where investors sell stocks and rotate into assets perceived to be more stable during periods of uncertainty. They pointed out that rate hikes often hit the most interest-sensitive parts of the market first, especially high-growth tech stocks, real estate, and smaller companies with heavier debt loads. Companies with stronger cash flow, lower leverage, and more predictable earnings usually hold up better under these conditions. That pattern was visible again today as investors reassessed which companies could handle higher rates most easily.

Looking ahead, analysts expect volatility to remain high next week as new economic data is released, including inflation figures, consumer confidence readings, and updates on employment trends. These reports will help investors judge whether the Federal Reserve may slow the pace of future hikes or continue tightening policy if inflation stays elevated. If the incoming data shows that inflation remains sticky, the market could face another round of pressure. On the other hand, softer economic numbers might ease concerns and support a recovery in stocks.

For now, the main takeaway is that the central bank’s decision changed market expectations in a single day. What began as a routine policy announcement turned into a sharp reminder that interest rates still have a powerful effect on stock prices, sector performance, and investor confidence. The selloff showed how quickly markets can react when monetary policy moves in a direction that traders did not fully expect. It also highlighted the uneven impact of rate hikes, with some sectors suffering heavily while others benefit from the same macroeconomic shift.

Investors will now be watching for signs of stabilization, but much depends on how the next few data releases shape the outlook for the economy. If inflation starts to ease and the Fed signals a more gradual approach, markets may recover some of today’s losses. If not, the pressure on equities could continue, especially in the technology sector. Either way, the announcement has set the tone for a more cautious trading environment in the near term.
"""

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": "You are an expert summarizer. Your job is to extract the most important information from text and present it concisely in 3 bullet points. Each bullet should be 1-2 sentences maximum. Focus on key facts, main ideas, and actionable insights. Avoid fluff or repetition."
        },
        {
            "role": "user",
            "content": f"""Summarize the following text in exactly 3 bullet points:

Rules:
1. Each bullet = 1-2 sentences max
2. Focus on key facts and main ideas
3. No repetition between bullets
4. Make each bullet actionable or informative
5. Use plain language, no jargon

Text to summarize:
{text}

Output format (exactly 3 bullets):
- Bullet 1
- Bullet 2
- Bullet 3
"""
        }
    ],
    temperature=0.2,  # Lower temperature = more consistent, focused output
    max_tokens=300    # Prevent overly long responses
)

print(response.choices[0].message.content)