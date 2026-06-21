#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsPolicyDigest(AlipayModel):
    effect_end_time: Optional[str] = None
    effect_start_time: Optional[str] = None
    out_policy_no: Optional[str] = None
    policy_no: Optional[str] = None
    policy_status: Optional[str] = None
    policy_type: Optional[str] = None
    premium: Optional[str] = None
    sum_insured: Optional[str] = None
    surrender_amount: Optional[str] = None
    surrender_time: Optional[str] = None
