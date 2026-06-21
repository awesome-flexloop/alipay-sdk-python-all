#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CaSystemCrossPage import CaSystemCrossPage
from alipay.aop.api.domain.CaSystemMainBody import CaSystemMainBody
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CaSystemSignArea(AlipayModel):
    ca_system_cross_page: Optional[CaSystemCrossPage] = None
    ca_system_main_body: Optional[CaSystemMainBody] = None
    external_seal_type: Optional[str] = None
    location_type: Optional[str] = None
    position_type: Optional[str] = None
    rotate_angle: Optional[str] = None
    seal_height: Optional[str] = None
    seal_id: Optional[str] = None
    seal_pic_addr: Optional[str] = None
    seal_width: Optional[str] = None
