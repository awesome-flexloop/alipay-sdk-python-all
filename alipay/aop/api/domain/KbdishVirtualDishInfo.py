#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishVirtualDishInfo(AlipayModel):
    catetory_id: Optional[str] = None
    create_user: Optional[str] = None
    dish_id: Optional[str] = None
    ext_info: Optional[str] = None
    shop_id: Optional[str] = None
    sort: Optional[str] = None
    update_user: Optional[str] = None
