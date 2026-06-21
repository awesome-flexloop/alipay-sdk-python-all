#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShopOrderConfigInfo import ShopOrderConfigInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringConfigModifyModel(AlipayModel):
    request_id: Optional[str] = None
    shop_config_list: Optional[List[ShopOrderConfigInfo]] = None
