#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GuessQuestion(AlipayModel):
    question_content: Optional[str] = None
    question_id: Optional[str] = None
    question_type: Optional[str] = None
    scene_type: Optional[str] = None
