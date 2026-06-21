#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozAuthenticationFaceSearchQueryModel(AlipayModel):
    blob: Optional[str] = None
    device_num: Optional[str] = None
    group: Optional[str] = None
    zim_id: Optional[str] = None
