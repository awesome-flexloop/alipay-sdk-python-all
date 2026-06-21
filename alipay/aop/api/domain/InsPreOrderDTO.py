#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsQuoteDTO import InsQuoteDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsPreOrderDTO(AlipayModel):
    biz_id: Optional[str] = None
    partner_org_id: Optional[str] = None
    policy_no: Optional[str] = None
    pre_order_id: Optional[str] = None
    product_plan_id: Optional[str] = None
    quote_info: Optional[InsQuoteDTO] = None
    recommend_flow_id: Optional[str] = None
    status: Optional[str] = None
