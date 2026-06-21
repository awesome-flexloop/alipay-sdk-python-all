#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneQuoteDetailQueryModel(AlipayModel):
    out_order_id: Optional[str] = None
    partner_org_id: Optional[str] = None
    product_plan_id: Optional[str] = None
    quote_id: Optional[str] = None
