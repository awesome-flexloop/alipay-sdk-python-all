#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoLogisticsExpressPriceQueryModel(AlipayModel):
    area_type: Optional[str] = None
    from_code: Optional[str] = None
    logis_merch_code: Optional[str] = None
    product_type_code: Optional[str] = None
    to_code: Optional[str] = None
