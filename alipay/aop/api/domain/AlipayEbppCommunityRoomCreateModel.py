#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityRoomCreateModel(AlipayModel):
    community_short_name: Optional[str] = None
    out_room_id: Optional[str] = None
    owner_mobile: Optional[str] = None
    owner_name: Optional[str] = None
    room_desc: Optional[str] = None
    room_value: Optional[str] = None
