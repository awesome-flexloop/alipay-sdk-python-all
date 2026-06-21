#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserPointSendModel(AlipayModel):
    ext_info: Optional[str] = None
    out_biz_no: Optional[str] = None
    point: Optional[str] = None
    scene_type: Optional[str] = None
