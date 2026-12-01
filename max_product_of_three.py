{\rtf1\ansi\ansicpg936\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\margl1440\margr1440\vieww29200\viewh16260\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 def solution(A):\
    numbers = sorted(A)\
\
    # Multiply the three largest numbers.\
    product1 = numbers[-1] * numbers[-2] * numbers[-3]\
\
    # Two negative numbers can make a large positive product.\
    product2 = numbers[0] * numbers[1] * numbers[-1]\
\
    return max(product1, product2)\
}