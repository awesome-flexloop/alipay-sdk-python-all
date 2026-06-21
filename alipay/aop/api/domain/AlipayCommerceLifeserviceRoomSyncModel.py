#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LifeServiceAttr import LifeServiceAttr
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLifeserviceRoomSyncModel(AlipayModel):
    out_room_id: Optional[str] = None
    room_attrs: Optional[List[LifeServiceAttr]] = None
    room_category: Optional[str] = None
    room_id: Optional[str] = None
    room_name: Optional[str] = None
    room_pics: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
