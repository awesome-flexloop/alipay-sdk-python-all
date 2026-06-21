#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpRatioInfo import EpRatioInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpCoInvestInfo(AlipayModel):
    build_date: Optional[str] = None
    crn: Optional[str] = None
    direct_ratio: Optional[str] = None
    industry: Optional[str] = None
    legal_representative: Optional[str] = None
    means: Optional[str] = None
    name: Optional[str] = None
    province: Optional[str] = None
    ratio: Optional[List[EpRatioInfo]] = None
    register_capital: Optional[str] = None
    register_capital_text: Optional[str] = None
