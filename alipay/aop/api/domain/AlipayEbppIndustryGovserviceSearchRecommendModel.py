#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryGovserviceSearchRecommendModel(AlipayModel):
    channel: Optional[str] = None
    identify_id: Optional[str] = None
    open_id: Optional[str] = None
    query: Optional[str] = None
    search_score: Optional[str] = None
    user_id: Optional[str] = None
