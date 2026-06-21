#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScoreRangeInfoDTO(AlipayModel):
    category_score_max: Optional[str] = None
    category_score_min: Optional[str] = None
    crowd_score_max: Optional[str] = None
    crowd_score_min: Optional[str] = None
    crowd_score_type: Optional[str] = None
    sale_score_max: Optional[str] = None
    sale_score_min: Optional[str] = None
