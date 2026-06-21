#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchScoreInfoBO(AlipayModel):
    authority_score: Optional[str] = None
    quality_score: Optional[str] = None
    relevance_score: Optional[str] = None
    timeliness_score: Optional[str] = None
