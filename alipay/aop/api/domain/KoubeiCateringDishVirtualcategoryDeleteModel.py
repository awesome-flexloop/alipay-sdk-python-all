#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishVirtualcategoryDeleteModel(AlipayModel):
    catetory_name: Optional[str] = None
    out_shop_id: Optional[str] = None
    shop_id: Optional[str] = None
