#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NotifyInfo(AlipayModel):
    biz_id: Optional[str] = None
    biz_no: Optional[str] = None
    notify_id: Optional[str] = None
    send_result: Optional[str] = None
    send_times: Optional[str] = None
