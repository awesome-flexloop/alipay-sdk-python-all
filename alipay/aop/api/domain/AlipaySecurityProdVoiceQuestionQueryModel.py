#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdVoiceQuestionQueryModel(AlipayModel):
    cur_answer: Optional[str] = None
    cur_answer_type: Optional[str] = None
    event_id: Optional[str] = None
    phase: Optional[str] = None
    scene_code: Optional[str] = None
