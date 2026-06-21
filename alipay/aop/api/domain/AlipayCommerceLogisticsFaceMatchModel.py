#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFaceMatchModel(AlipayModel):
    biz_type: Optional[str] = None
    face_group: Optional[str] = None
    face_image: Optional[str] = None
    face_rectangle: Optional[str] = None
    merchant_code: Optional[str] = None
