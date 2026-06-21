#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AccessLadderPriceDto import AccessLadderPriceDto
from alipay.aop.api.domain.AccessSkuAttrValueDto import AccessSkuAttrValueDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccessQuotationDto(AlipayModel):
    currency_code: Optional[str] = None
    effective_date: Optional[str] = None
    expire_date: Optional[str] = None
    ladder_price: Optional[str] = None
    ladder_price_list: Optional[List[AccessLadderPriceDto]] = None
    origin_unit_price: Optional[str] = None
    sku_attr_value_list: Optional[List[AccessSkuAttrValueDto]] = None
    source_sku_id: Optional[str] = None
    unit_price: Optional[str] = None
