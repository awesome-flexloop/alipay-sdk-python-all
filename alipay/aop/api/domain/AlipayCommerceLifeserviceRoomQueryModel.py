#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLifeserviceRoomQueryModel(AlipayModel):
    out_room_ids: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    room_ids: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
