#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TinyFaceUserInfo(AlipayModel):
    ext_info: Optional[str] = None
    face_id: Optional[str] = None
    unique_id: Optional[str] = None
