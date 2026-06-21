#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpBenefitDataVO(AlipayModel):
    benefit_logo: Optional[str] = None
    benefit_main_title: Optional[str] = None
    benefit_merchant_name: Optional[str] = None
    benefit_sub_title: Optional[str] = None
    brand_logo: Optional[str] = None
    distance_desc: Optional[str] = None
    floor_amount: Optional[str] = None
    prize: Optional[str] = None
    prize_unit: Optional[str] = None
    status: Optional[str] = None
