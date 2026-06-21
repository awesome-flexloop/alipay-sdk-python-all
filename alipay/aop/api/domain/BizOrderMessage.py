#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizOrderMessage(AlipayModel):
    biz_flow_id: Optional[str] = None
    biz_value: Optional[str] = None
    create_time: Optional[str] = None
    message_id: Optional[str] = None
    message_type: Optional[str] = None
