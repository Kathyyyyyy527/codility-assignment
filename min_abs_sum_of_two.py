{\rtf1\ansi\ansicpg936\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 def solution(A):\
    numbers = sorted(A)\
    left = 0\
    right = len(numbers) - 1\
    best = abs(numbers[left] + numbers[right])\
\
    # Include left == right because the same element can be used twice.\
    while left <= right:\
        total = numbers[left] + numbers[right]\
        best = min(best, abs(total))\
\
        if total == 0:\
            return 0\
\
        # Move one pointer to bring the sum closer to zero.\
        if total < 0:\
            left += 1\
        else:\
            right -= 1\
\
    return best}