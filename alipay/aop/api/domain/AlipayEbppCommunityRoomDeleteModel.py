#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityRoomDeleteModel(AlipayModel):
    community_short_name: Optional[str] = None
    out_room_id: Optional[str] = None
    room_id: Optional[str] = None
