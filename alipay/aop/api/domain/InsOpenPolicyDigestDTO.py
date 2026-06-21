#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsOpenPolicyLiabilityDigestDTO import InsOpenPolicyLiabilityDigestDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsOpenPolicyDigestDTO(AlipayModel):
    inst_id: Optional[str] = None
    inst_policy_no: Optional[str] = None
    liabilities: Optional[List[InsOpenPolicyLiabilityDigestDTO]] = None
    policy_effect_time: Optional[str] = None
    policy_end_time: Optional[str] = None
    policy_no: Optional[str] = None
    policy_status: Optional[str] = None
    pre_order_id: Optional[str] = None
    premium: Optional[str] = None
    product_code: Optional[str] = None
    self_delivery_sum_insured: Optional[str] = None
    sum_insured: Optional[str] = None
