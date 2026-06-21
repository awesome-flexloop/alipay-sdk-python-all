#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationBenefitStatusCallbackModel(AlipayModel):
    benefit_id: Optional[str] = None
    benefit_instance_id: Optional[str] = None
    merchant_id: Optional[str] = None
    order_id: Optional[str] = None
    owner_id: Optional[str] = None
    plan_id: Optional[str] = None
    status: Optional[str] = None
    update_time: Optional[str] = None
