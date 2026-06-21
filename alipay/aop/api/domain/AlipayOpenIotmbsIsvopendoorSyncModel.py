#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotmbsIsvopendoorSyncModel(AlipayModel):
    face_id: Optional[str] = None
    project_id: Optional[str] = None
    room_num: Optional[str] = None
    sn: Optional[str] = None
