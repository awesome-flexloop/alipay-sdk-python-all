#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JourneyServiceChangeInfo(AlipayModel):
    change_status: Optional[str] = None
    detail_url: Optional[str] = None
    ext_info: Optional[List[OrderExtInfo]] = None
    remind_content: Optional[str] = None
