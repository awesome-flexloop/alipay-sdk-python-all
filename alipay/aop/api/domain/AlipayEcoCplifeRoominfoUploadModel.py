#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CplifeRoomInfo import CplifeRoomInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCplifeRoominfoUploadModel(AlipayModel):
    batch_id: Optional[str] = None
    community_id: Optional[str] = None
    room_info_set: Optional[List[CplifeRoomInfo]] = None
