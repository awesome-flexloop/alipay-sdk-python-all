#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MarketingParamBean import MarketingParamBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiscountActivityBean(AlipayModel):
    activity_desc: Optional[str] = None
    activity_detail_id: Optional[str] = None
    activity_id: Optional[str] = None
    activity_name: Optional[str] = None
    activity_type: Optional[str] = None
    marketing_param: Optional[MarketingParamBean] = None
    participate_id: Optional[str] = None
    participate_type: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
