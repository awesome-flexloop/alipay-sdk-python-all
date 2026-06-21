#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AttributeVO import AttributeVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemAttrGroupVO(AlipayModel):
    item_attr_list: Optional[List[AttributeVO]] = None
    product_attr_list: Optional[List[AttributeVO]] = None
    sale_attr_list: Optional[List[AttributeVO]] = None
    sku_attr_list: Optional[List[AttributeVO]] = None
    spu_attr_list: Optional[List[AttributeVO]] = None
