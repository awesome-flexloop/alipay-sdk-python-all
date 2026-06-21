#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsHealthGainFlowResult(AlipayModel):
    biz_type: Optional[str] = None
    entrance: Optional[str] = None
    new_sum_insured: Optional[str] = None
    offer_time: Optional[str] = None
    old_sum_insured: Optional[str] = None
    out_biz_no: Optional[str] = None
    policy_no: Optional[str] = None
    product_group_biz_type: Optional[str] = None
    source: Optional[str] = None
    sp_no: Optional[str] = None
    user_id: Optional[str] = None
