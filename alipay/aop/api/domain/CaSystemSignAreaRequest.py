#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CaSystemCrossPageRequest import CaSystemCrossPageRequest
from alipay.aop.api.domain.CaSystemMainBodyRequest import CaSystemMainBodyRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CaSystemSignAreaRequest(AlipayModel):
    ca_system_cross_page_request: Optional[CaSystemCrossPageRequest] = None
    ca_system_main_body_request: Optional[CaSystemMainBodyRequest] = None
    location_type: Optional[str] = None
    position_type: Optional[str] = None
    seal_id: Optional[str] = None
    seal_pic_addr: Optional[str] = None
