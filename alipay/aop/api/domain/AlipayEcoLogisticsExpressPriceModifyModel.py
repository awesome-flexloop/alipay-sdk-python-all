#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoLogisticsExpressPriceModifyModel(AlipayModel):
    area_type: Optional[str] = None
    extra_weight_price: Optional[str] = None
    extra_weight_unit: Optional[str] = None
    from_code: Optional[str] = None
    logis_merch_code: Optional[str] = None
    preset_weight: Optional[str] = None
    preset_weight_price: Optional[str] = None
    product_type_code: Optional[str] = None
    to_code: Optional[str] = None
