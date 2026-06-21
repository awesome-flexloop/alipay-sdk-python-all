#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommunityPicInfo(AlipayModel):
    activity_pic_list: Optional[str] = None
    gate_pic_list: Optional[str] = None
    inner_env_pic_list: Optional[str] = None
    parking_pic_list: Optional[str] = None
