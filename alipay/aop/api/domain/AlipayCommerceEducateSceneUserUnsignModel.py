#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSceneUserUnsignModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_school_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    face_open_id: Optional[str] = None
    face_user_id: Optional[str] = None
