#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCplifeRoominfoDeleteModel(AlipayModel):
    batch_id: Optional[str] = None
    community_id: Optional[str] = None
    out_room_id_set: Optional[str] = None
