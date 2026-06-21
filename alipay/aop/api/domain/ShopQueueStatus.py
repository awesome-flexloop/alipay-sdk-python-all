#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopQueueStatus(AlipayModel):
    queue_id: Optional[str] = None
    queue_status: Optional[str] = None
    queue_wait: Optional[str] = None
    queue_wait_time: Optional[str] = None
