#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScoreDetailInfo(AlipayModel):
    score: Optional[str] = None
    score_code: Optional[str] = None
    score_name: Optional[str] = None
