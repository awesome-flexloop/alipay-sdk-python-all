#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemThirdPartyInfo(AlipayModel):
    item_id: Optional[str] = None
    item_logo_url: Optional[str] = None
    item_name: Optional[str] = None
    quantity: Optional[str] = None
    sku_id: Optional[str] = None
