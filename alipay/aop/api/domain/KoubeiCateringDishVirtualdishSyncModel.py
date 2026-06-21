#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbVirtualShopInfo import KbVirtualShopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishVirtualdishSyncModel(AlipayModel):
    create_user: Optional[str] = None
    kbdish_virtual_dish_info_list: Optional[List[KbVirtualShopInfo]] = None
    update_user: Optional[str] = None
