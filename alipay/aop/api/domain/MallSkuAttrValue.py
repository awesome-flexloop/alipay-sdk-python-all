#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MallSkuAttrValue(AlipayModel):
    attr_en_name: Optional[str] = None
    attr_en_value: Optional[str] = None
    attr_id: Optional[str] = None
    attr_name: Optional[str] = None
    attr_value: Optional[str] = None
    attr_value_id: Optional[str] = None
    sku_id: Optional[str] = None
