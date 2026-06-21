#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryGovserviceRecommendQueryModel(AlipayModel):
    actual_city_code: Optional[str] = None
    channel: Optional[str] = None
    city_code: Optional[str] = None
    identify_id: Optional[str] = None
    open_id: Optional[str] = None
    pid: Optional[str] = None
    query: Optional[str] = None
    recommend_token: Optional[str] = None
    user_id: Optional[str] = None
