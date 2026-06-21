#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SearchProductOrientedRuleOpenApi import SearchProductOrientedRuleOpenApi
from alipay.aop.api.domain.SearchProductPeriod import SearchProductPeriod
from alipay.aop.api.domain.SearchProductRegion import SearchProductRegion
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchBoxExclusiveMarketingInfoRequest(AlipayModel):
    action: Optional[str] = None
    action_type: Optional[str] = None
    action_url: Optional[str] = None
    applier_id: Optional[str] = None
    brand_id: Optional[str] = None
    item_id: Optional[str] = None
    material_link: Optional[str] = None
    material_type: Optional[str] = None
    oriented_rules: Optional[SearchProductOrientedRuleOpenApi] = None
    serv_code: Optional[str] = None
    target_period: Optional[SearchProductPeriod] = None
    target_region: Optional[List[SearchProductRegion]] = None
    title: Optional[str] = None
