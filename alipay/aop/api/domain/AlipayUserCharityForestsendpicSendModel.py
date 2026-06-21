#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCharityForestsendpicSendModel(AlipayModel):
    forest_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    pic_ext_info: Optional[str] = None
    pic_url: Optional[str] = None
    shoot_time: Optional[str] = None
