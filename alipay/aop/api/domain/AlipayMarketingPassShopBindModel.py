#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingPassShopBindModel(AlipayModel):
    is_appending: Optional[str] = None
    shop_list: Optional[str] = None
    tpl_id: Optional[str] = None
