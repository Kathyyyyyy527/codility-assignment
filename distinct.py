{\rtf1\ansi\ansicpg936\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 def solution(A):\
    if not A:\
        return 0\
\
    # Sort so equal numbers are next to each other.\
    numbers = sorted(A)\
    count = 1\
\
    # Count a new value each time the number changes.\
    for i in range(1, len(numbers)):\
        if numbers[i] != numbers[i - 1]:\
            count += 1\
\
    return count}