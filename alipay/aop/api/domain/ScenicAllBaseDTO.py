#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScenicAllBaseDTO(AlipayModel):
    avatar: Optional[str] = None
    avatar_video: Optional[str] = None
    city: Optional[str] = None
    color_thief: Optional[str] = None
    confort_level: Optional[str] = None
    description: Optional[str] = None
    introduction: Optional[str] = None
    open_time: Optional[str] = None
    scenery_name: Optional[str] = None
    scenic_id: Optional[str] = None
