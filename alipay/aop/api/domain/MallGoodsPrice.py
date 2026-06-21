#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MallLadderPriceDTO import MallLadderPriceDTO
from alipay.aop.api.domain.MallSkuAttrValue import MallSkuAttrValue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MallGoodsPrice(AlipayModel):
    attr_value_list: Optional[List[MallSkuAttrValue]] = None
    contract_code: Optional[str] = None
    currency_code: Optional[str] = None
    effective_date: Optional[str] = None
    expire_date: Optional[str] = None
    goods_id: Optional[str] = None
    goods_quotation_id: Optional[str] = None
    is_ladder_price: Optional[str] = None
    ladder_price_list: Optional[List[MallLadderPriceDTO]] = None
    product_name: Optional[str] = None
    sku_id: Optional[str] = None
    supplier_code: Optional[str] = None
    supplier_id: Optional[str] = None
    tax_rate: Optional[str] = None
    unit_price: Optional[str] = None
