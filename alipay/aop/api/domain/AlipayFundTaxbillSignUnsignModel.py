#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTaxbillSignUnsignModel(AlipayModel):
    biz_scene: Optional[str] = None
    contractor_code: Optional[str] = None
    employer_code: Optional[str] = None
    identification_in_belonging_employer: Optional[str] = None
    product_code: Optional[str] = None
    tax_optimization_mode: Optional[str] = None
