#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApeItemMaterial(AlipayModel):
    attribute: Optional[str] = None
    custom: Optional[str] = None
    goods_detail_pic_list: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    material_pic: Optional[str] = None
    price_privilege: Optional[str] = None
