#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateFacepayApplyModel(AlipayModel):
    ext_info: Optional[str] = None
    face_open_id: Optional[str] = None
    face_uid: Optional[str] = None
    scene: Optional[str] = None
    school_stdcode: Optional[str] = None
