#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShopExtInfo import ShopExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandShopCloseModel(AlipayModel):
    ext_infos: Optional[List[ShopExtInfo]] = None
    ip_role_id: Optional[str] = None
    shop_id: Optional[str] = None
    store_id: Optional[str] = None
