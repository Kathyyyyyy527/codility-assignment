{\rtf1\ansi\ansicpg936\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 def solution(A):\
    left = 0\
    right = len(A) - 1\
    count = 0\
\
    while left <= right:\
        # Count the larger absolute value at the two ends.\
        value = max(abs(A[left]), abs(A[right]))\
        count += 1\
\
        # Skip duplicates of this absolute value at both ends.\
        while left <= right and abs(A[left]) == value:\
            left += 1\
        while left <= right and abs(A[right]) == value:\
            right -= 1\
\
    return count}