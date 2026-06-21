#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LifeServiceRoomInfo import LifeServiceRoomInfo
from alipay.aop.api.domain.LifeServiceShopInfo import LifeServiceShopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LifeServiceBookInfo(AlipayModel):
    book_id: Optional[str] = None
    room_infos: Optional[List[LifeServiceRoomInfo]] = None
    shop_info: Optional[LifeServiceShopInfo] = None
