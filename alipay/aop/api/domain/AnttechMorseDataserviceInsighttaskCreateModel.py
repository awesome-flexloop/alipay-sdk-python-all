#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsightBrand import InsightBrand
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechMorseDataserviceInsighttaskCreateModel(AlipayModel):
    brands: Optional[List[InsightBrand]] = None
    consult_id: Optional[str] = None
    type_info: Optional[str] = None
