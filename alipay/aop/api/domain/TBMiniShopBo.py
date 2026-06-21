#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemBo import ItemBo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TBMiniShopBo(AlipayModel):
    address: Optional[str] = None
    attribute: Optional[str] = None
    coupons: Optional[List[ItemBo]] = None
    items: Optional[List[ItemBo]] = None
    logo_url: Optional[str] = None
    mini_shop_id: Optional[str] = None
    shop_head_name: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
