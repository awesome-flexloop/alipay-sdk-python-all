#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LifeServiceAttr import LifeServiceAttr
from alipay.aop.api.domain.LifeServiceShopBusinessTime import LifeServiceShopBusinessTime
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLifeserviceShopdecorationSyncModel(AlipayModel):
    shop_business_time: Optional[List[LifeServiceShopBusinessTime]] = None
    shop_commercial_tags: Optional[str] = None
    shop_decoration_attrs: Optional[List[LifeServiceAttr]] = None
    shop_id: Optional[str] = None
    shop_logo: Optional[str] = None
    shop_vibes_images: Optional[str] = None
