# -*- coding: utf-8 -*-
import io,re
src='episodes/01-porsche-vw/04-script-v5.md'; dst='episodes/01-porsche-vw/04-script-v6.md'
s=io.open(src,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a))
    s=s.replace(a,b)
# B01
rep(u"At its intraday peak, by market value, Volkswagen was the most valuable company in the world. 370 billion dollars.",
    u"At its intraday peak, by market value, Volkswagen was, briefly, the most valuable company in the world. 370 billion dollars.")
rep(u"was worth 343. It held the title briefly. And the people","was worth 343. And the people")
rep(u"VW at $370bn against Exxon Mobil's $343bn, with EUR 296bn of voting stock at the peak \u2014 F001, F002, F003, F035",
    u"VW at $370bn at its intraday peak against Exxon Mobil's $343bn at Monday's close \u2014 F001, F002, F003, F035")
# B03 sources
i=s.index('## B03 '); j=s.index('## B04 ')
b=s[i:j]; assert 'SOURCES: F028, F032, F014\n' in b
s=s[:i]+b.replace('SOURCES: F028, F032, F014\n','SOURCES: F028, F032, F014, F045\n')+s[j:]
# B05 dash
rep(u"to 75 percent \u2014 bearing in mind, it said,",u"to 75 percent, bearing in mind, it said,")
# B08
rep(u"NARRATION: Reuters called it a surprise announcement. And it landed in a market that had nothing left in it. CNBC reported one count: on the Thursday before,",
    u"NARRATION: The release landed in a market that had nothing left in it. By a count CNBC reported, on the Thursday before,")
rep(u"VISUAL: A newspaper column under the lamp, the word SURPRISE underscored in brass.",
    u"VISUAL: The release page dropping onto an empty order desk, one lamp above it.")
# B09
rep(u"The New York Times printed one analyst's reading of it, from Horst Schneider of HSBC: Porsche heads",
    u"One analyst, Horst Schneider of HSBC, read it this way: Porsche heads")
i=s.index('## B09 '); j=s.index('## B10 ')
b=s[i:j]; assert 'SOURCES: F042, F001, F028\n' in b
s=s[:i]+b.replace('SOURCES: F042, F001, F028\n','SOURCES: F042, F001, F028, F037\n')+s[j:]
# B10
rep(u"Volkswagen, for one morning the most valuable company in the world by market value, could",
    u"Volkswagen, briefly the most valuable company in the world by market value, could")
rep(u"SOURCES: F042, F038, F001\n",u"SOURCES: F042, F038, F001, F035\n")
# B11
rep(u"Then the peak gave way. CNBC reported the stock paring its gains to 30 percent up, at 680 euros. On the Wednesday, Porsche SE answered in public, in its own words: Porsche SE denies all responsibility for these market distortions. It said it had not been active in the market during the price movements, and that it had informed BaFin in advance.",
    u"Then the peak gave way. The stock pared its gains to 30 percent up, at 680 euros on CNBC's report. On the Wednesday came the company's own words: Porsche SE denies all responsibility for these market distortions. It had not been active in the market during the price movements, it said, and it had informed BaFin in advance.")
# B14
rep(u" A failed attempt, in its words, to acquire a much larger company.",u"")
rep(u"SOURCES: F007, F009, F031\nHEADLINE: around EUR 10bn of debt from the failed takeover (NYT, 2012) \u2014 F009, F031",
    u"SOURCES: F007, F009\nHEADLINE: around EUR 10bn of debt from the failed takeover (NYT, 2012) \u2014 F009")
# B15
rep(u"Volkswagen had begun talks with Porsche that year, the same paper wrote.",
    u"The two automakers, the same paper wrote, had been in discussions since 2009.")
# B19
rep(u"In November the holding company's own numbers arrived. A loss before tax of 4.4 billion euros for the 2008/09 financial year. And a credit line of 10.75 billion euros, replaced by a new one. By December,",
    u"In November, the holding company reported a loss before tax of 4.4 billion euros for its 2008/09 financial year. By December,")
rep(u"VISUAL: A credit agreement under the lamp, one page lifted off and another laid down.",
    u"VISUAL: An annual-results page under the lamp, the loss line ringed in oxblood.")
rep(u"HEADLINE: EUR 4.4bn loss before tax FY 2008/09, and the EUR 10.75bn credit line replaced, Nov 2009 \u2014 F009",
    u"HEADLINE: EUR 4.4bn loss before tax, FY 2008/09, reported Nov 2009 \u2014 F009")
# B21
rep(u"cash reserves, against 320 million euros of targeted cost savings.",u"cash reserves.")
rep(u"HEADLINE: Porsche SE kept 32.2% of VW's capital and, per the NYT, 50.7% of the common stock after the 2012 sale \u2014 F013",
    u"HEADLINE: Porsche SE kept 32.2% of VW's capital and, per the NYT, 50.7% of the common stock after the 2012 sale; VW targeted EUR 320m of cost savings (NYT) \u2014 F013, F045")
# B25
rep(u"go into software and electric vehicles.",u"go into software and electric vehicles. Something of Porsche SE's own hung on that 82.50.")
i=s.index('## B25 '); j=s.index('## B26 ')
b=s[i:j]; assert 'SOURCES: F022, F046\n' in b
b=b.replace('SOURCES: F022, F046\n','SOURCES: F022, F046, F019\n').replace(u"VISUAL: Number card: EUR 9.4 BN RAISED.\n",u"VISUAL: Number card: EUR 9.4 BN RAISED.\nVISUAL: The Porsche SE node at the edge of the exchange hall, unlit except for a thin brass rim.\n")
s=s[:i]+b+s[j:]
# B26
rep(u"The same report called it a venture into turbulent markets. War in Ukraine, inflation, rising interest rates, an energy crunch, and the Stoxx 600 had fallen into bear-market territory the week before. Among European offerings, by Refinitiv's figures, only Enel in 1999 and Deutsche Telekom in 1996 had been bigger.",
    u"The Associated Press called it a venture into turbulent markets: war in Ukraine, inflation, rising interest rates, an energy crunch. By Refinitiv's figures, only two European offerings had been bigger.")
# B32
rep(u"Lower Saxony: 20.0 percent \u2014 the same 20",u"Lower Saxony: 20.0 percent, the same 20")

# Reorder B30 / B31: money first, then what one share stops
a=s.index('## B30 '); m=s.index('## B31 '); z=s.index('## B32 ')
stops=s[a:m]; money=s[m:z]
money=money.replace('## B31 ','## B30 ',1)
stops=stops.replace('## B30 ','## B31 ',1)
def r2(t,x,y):
    assert t.count(x)==1,x
    return t.replace(x,y)
stops=r2(stops,u"One share past a quarter stops",u"That one share past a quarter stops")
stops=r2(stops,u"VISUAL: The same law book from earlier, the three-quarters clause ringed again.",u"VISUAL: The same law book from earlier, the three-quarters clause ringed again, the single oxblood share laid on it.")
s=s[:a]+money+stops+s[z:]
s=s.replace(u"\u2014 v5\nTitle:",u"\u2014 v6\nTitle:",1)
io.open(dst,'w',encoding='utf-8',newline='\n').write(s)
print('written')
