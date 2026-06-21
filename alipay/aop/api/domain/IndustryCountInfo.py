#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpIndicatorIndustryCountInfo import EpIndicatorIndustryCountInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndustryCountInfo(AlipayModel):
    member_industry: Optional[List[EpIndicatorIndustryCountInfo]] = None
    nephew_industry: Optional[List[EpIndicatorIndustryCountInfo]] = None
    unrelated_industry: Optional[List[EpIndicatorIndustryCountInfo]] = None
