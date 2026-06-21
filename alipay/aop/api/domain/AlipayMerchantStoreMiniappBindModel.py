#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShopAppRelation import ShopAppRelation
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantStoreMiniappBindModel(AlipayModel):
    operation: Optional[str] = None
    shop_app_relation: Optional[List[ShopAppRelation]] = None
