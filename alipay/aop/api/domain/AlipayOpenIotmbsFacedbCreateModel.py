#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotmbsFacedbCreateModel(AlipayModel):
    face_id: Optional[str] = None
    face_image: Optional[str] = None
    floor_num: Optional[str] = None
    phone_no: Optional[str] = None
    project_id: Optional[str] = None
    sn: Optional[str] = None
