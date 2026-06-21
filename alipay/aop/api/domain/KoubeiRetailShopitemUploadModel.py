#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RequestExtShopItem import RequestExtShopItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailShopitemUploadModel(AlipayModel):
    shop_items: Optional[List[RequestExtShopItem]] = None
