#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEntertainmentCardSyncModel(AlipayModel):
    active_date: Optional[str] = None
    biz_date: Optional[str] = None
    expire_date: Optional[str] = None
    level: Optional[str] = None
    message_flag: Optional[str] = None
    open_id: Optional[str] = None
    serial_number: Optional[str] = None
    template_code: Optional[str] = None
    user_id: Optional[str] = None
