#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaidOuterCardCycleInfoDTO(AlipayModel):
    alipay_deduct_agreement: Optional[str] = None
    alipay_deduct_product_code: Optional[str] = None
    alipay_deduct_scene: Optional[str] = None
    close_reason: Optional[str] = None
    cycle_type: Optional[str] = None
    open_status: Optional[str] = None
