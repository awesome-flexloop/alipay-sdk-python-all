#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StructureServiceInfo(AlipayModel):
    alcohol: Optional[str] = None
    booking: Optional[str] = None
    box: Optional[str] = None
    byo: Optional[str] = None
    chinese_svc: Optional[str] = None
    parking: Optional[str] = None
    takeout: Optional[str] = None
    tel_rsvt: Optional[str] = None
    tips: Optional[str] = None
    wifi: Optional[str] = None
