#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderParticipantInfo(AlipayModel):
    ext_info: Optional[List[OrderExtInfo]] = None
    logo_material_id: Optional[str] = None
    name: Optional[str] = None
    short_name: Optional[str] = None
    type: Optional[str] = None
    uid: Optional[str] = None
