#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsHealthSendFlowResult(AlipayModel):
    biz_type: Optional[str] = None
    entrance: Optional[str] = None
    offer_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_group_biz_type: Optional[str] = None
    product_sum_insured: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
