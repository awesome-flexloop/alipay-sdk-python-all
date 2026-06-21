#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDecorationPolicyCancelApplyModel(AlipayModel):
    inst_policy_no: Optional[str] = None
    order_no: Optional[str] = None
    out_order_no: Optional[str] = None
    policy_no: Optional[str] = None
    surrender_flow_no: Optional[str] = None
