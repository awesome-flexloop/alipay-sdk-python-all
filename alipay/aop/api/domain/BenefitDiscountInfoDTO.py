#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitDiscountInfoDTO(AlipayModel):
    benefit_id: Optional[str] = None
    dilate: Optional[str] = None
    merchant_discount: Optional[str] = None
    platform_discount: Optional[str] = None
    promo_rule_key: Optional[str] = None
    promo_rule_value: Optional[str] = None
