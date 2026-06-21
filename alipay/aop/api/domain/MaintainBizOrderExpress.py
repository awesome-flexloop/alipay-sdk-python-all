#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MaintainBizOrderExpress(AlipayModel):
    create_time: Optional[str] = None
    express_code: Optional[str] = None
    express_no: Optional[str] = None
    sender_addr: Optional[str] = None
