#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PickUpInfo(AlipayModel):
    pick_up_address: Optional[str] = None
    pick_up_code: Optional[str] = None
    pick_up_shop_name: Optional[str] = None
    pick_up_type: Optional[str] = None
    table_num: Optional[str] = None
