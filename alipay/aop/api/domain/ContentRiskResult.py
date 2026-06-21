#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContentRiskDetail import ContentRiskDetail
from alipay.aop.api.domain.ContentRisks import ContentRisks
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContentRiskResult(AlipayModel):
    content_risk_details: Optional[List[ContentRiskDetail]] = None
    contents: Optional[List[ContentRisks]] = None
    result: Optional[str] = None
    rl_cnt: Optional[str] = None
