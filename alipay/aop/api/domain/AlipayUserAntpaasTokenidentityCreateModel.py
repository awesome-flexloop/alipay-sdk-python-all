#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAntpaasTokenidentityCreateModel(AlipayModel):
    biz_id: Optional[str] = None
    biz_scene: Optional[str] = None
    ext_info: Optional[str] = None
    ext_info_id: Optional[str] = None
    mobile: Optional[str] = None
    user_type: Optional[str] = None
