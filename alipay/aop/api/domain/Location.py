#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TipInfo import TipInfo
from alipay.aop.api.domain.TransportExtInfo import TransportExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Location(AlipayModel):
    angle: Optional[str] = None
    lat: Optional[str] = None
    location_ext_infos: Optional[List[TransportExtInfo]] = None
    lon: Optional[str] = None
    name: Optional[str] = None
    tips: Optional[TipInfo] = None
