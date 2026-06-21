#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMgpEventTriggerModel(AlipayModel):
    biz_type: Optional[str] = None
    event_code: Optional[str] = None
    open_id: Optional[str] = None
    unique_id: Optional[str] = None
    user_id: Optional[str] = None
