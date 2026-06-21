#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NorderTagPositionExtInfo import NorderTagPositionExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNordertagPositionCreateModel(AlipayModel):
    address: Optional[str] = None
    city: Optional[str] = None
    district: Optional[str] = None
    ext_info: Optional[NorderTagPositionExtInfo] = None
    operate: Optional[str] = None
    position_id: Optional[str] = None
    province: Optional[str] = None
    tag_position_name: Optional[str] = None
