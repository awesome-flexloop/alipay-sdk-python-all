#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopThirdPartyInfo(AlipayModel):
    store_id: Optional[str] = None
    store_logo_url: Optional[str] = None
    store_name: Optional[str] = None
