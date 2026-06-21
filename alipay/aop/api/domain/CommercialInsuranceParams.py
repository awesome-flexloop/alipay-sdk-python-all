#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommercialInsuranceParams(AlipayModel):
    insure_channel_code: Optional[str] = None
    insure_product_name: Optional[str] = None
    merchant_no: Optional[str] = None
    terminal_no: Optional[str] = None
