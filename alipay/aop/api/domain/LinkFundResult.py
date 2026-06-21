#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ChargeRateDTO import ChargeRateDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LinkFundResult(AlipayModel):
    fund_code: Optional[str] = None
    fund_name: Optional[str] = None
    product_id: Optional[str] = None
    rate_list: Optional[ChargeRateDTO] = None
