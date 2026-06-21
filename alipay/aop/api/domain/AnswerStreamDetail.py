#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnswerStreamDetail(AlipayModel):
    follow_question: Optional[str] = None
    general_bottom_line_answer: Optional[str] = None
    general_bottom_line_answer_hint: Optional[str] = None
    stream_out: Optional[str] = None
