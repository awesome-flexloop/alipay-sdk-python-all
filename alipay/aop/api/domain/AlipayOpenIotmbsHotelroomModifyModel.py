#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotmbsHotelroomModifyModel(AlipayModel):
    face_id: Optional[str] = None
    floor_num: Optional[str] = None
    source_sn_list: Optional[str] = None
    target_sn_list: Optional[str] = None
