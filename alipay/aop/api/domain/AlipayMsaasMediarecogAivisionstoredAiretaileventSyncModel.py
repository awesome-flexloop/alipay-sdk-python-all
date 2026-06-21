#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogAivisionstoredAiretaileventSyncModel(AlipayModel):
    content: Optional[str] = None
    date_time: Optional[str] = None
    isv_pid: Optional[str] = None
    order_id: Optional[str] = None
    report_type: Optional[str] = None
    shop_pid: Optional[str] = None
