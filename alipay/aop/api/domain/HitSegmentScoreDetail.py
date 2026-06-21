#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HitSegmentScoreDetail(AlipayModel):
    full_text_score: Optional[str] = None
    score: Optional[str] = None
    vector_score: Optional[str] = None
