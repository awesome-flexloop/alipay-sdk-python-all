#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScoreDetailInfo import ScoreDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CmtContentBackFlow(AlipayModel):
    cmt_status: Optional[str] = None
    content: Optional[str] = None
    out_trade_no: Optional[str] = None
    pictures: Optional[str] = None
    score_details: Optional[List[ScoreDetailInfo]] = None
    total_score: Optional[str] = None
    total_score_label: Optional[str] = None
