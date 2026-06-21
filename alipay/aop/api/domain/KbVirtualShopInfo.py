#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishVirtualCategoryInfo import KbdishVirtualCategoryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbVirtualShopInfo(AlipayModel):
    catetory_list: Optional[List[KbdishVirtualCategoryInfo]] = None
    shop_id: Optional[str] = None
