import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
def rep(a, b, count=1):
    global s
    assert s.count(a) == count, (a, s.count(a))
    s = s.replace(a, b)
rep(r"""\setCJKmainfont{Microsoft JhengHei}
""", r"""\setCJKmainfont{Microsoft JhengHei}
\renewcommand{\linenumbers}{} % 移除右側（行號）
""")
rep(r"\Author{Chang Ming Tsan \authormark{1}\orcidA{}, Firstname Lastname \authormark{2} and Firstname Lastname \authormark{2,*}}",
    r"\Author{謝秉辰 \authormark{1,*} and 組員姓名 \authormark{2}}")
rep(r"\AuthorNames{Chang Ming Tsan, Firstname Lastname and Firstname Lastname}",
    r"\AuthorNames{謝秉辰 and 組員姓名}")
rep(r"""\affiliation{1}{tku information management; 412631276@o365.tku.edu.tw}
\affiliation{2}{Affiliation 2; e-mail@e-mail.com}}""",
    r"""\affiliation{1}{淡江大學資訊管理學系; 412631516@o365.tku.edu.tw}
\affiliation{2}{淡江大學資訊管理學系; member@o365.tku.edu.tw}}""")
rep(r"\corres{Correspondence: e-mail@e-mail.com; Tel.: (optional; include country code; if there are multiple corresponding authors, add author initials) +xx-xxxx-xxx-xxxx (F.L.)}",
    r"\corres{Correspondence: 412631516@o365.tku.edu.tw}")
rep(r"\includegraphics[width=8.0 cm]{Definitions/logo-mdpi}", r"\includegraphics[width=5.0 cm]{tku-logo}")
rep(r"\subfloat[\centering]{\includegraphics[width=6.5cm]{Definitions/logo-mdpi}}",
    r"\subfloat[\centering]{\includegraphics[width=4.0cm]{tku-logo}}", 4)
rep(r"""\caption{This is a table. Tables should be placed in the main text near the first time they are~cited.\label{tab1}}
\begin{tabularx}{\textwidth}{CCC}
\toprule
\textbf{Title 1}	& \textbf{Title 2}	& \textbf{Title 3}\\
\midrule
Entry 1		& Data			& Data\\
Entry 2		& Data			& Data \textsuperscript{1}\\
\bottomrule
\end{tabularx}
\tablefooter{\textsuperscript{1} Tables may have a footer.}""",
r"""\caption{市場焦點\label{tab1}}
\centering
\begin{tabular}{llrrr}
\toprule
\textbf{時間} & \textbf{名稱} & \textbf{最新價} & \textbf{漲跌} & \textbf{漲跌\%}\\
\midrule
12/11 & 台積電     & 2,010.00 & $-$100  & $-$4.74\% \\
12/12 & 台積電 ADR & 330.97   & +6.71   & +2.07\% \\
12/12 & 輝達       & 127.530  & +1.96   & +1.56\% \\
\bottomrule
\end{tabular}""")
open(p, 'w', encoding='utf-8').write(s)
