#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringPosDeskCreateModel(AlipayModel):
    area_id: Optional[str] = None
    desk_name: Optional[str] = None
    max_num: Optional[str] = None
    num: Optional[str] = None
    shop_id: Optional[str] = None
