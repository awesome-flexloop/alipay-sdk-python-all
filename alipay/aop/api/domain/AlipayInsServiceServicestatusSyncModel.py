#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsServiceServicestatusSyncModel(AlipayModel):
    biz_data: Optional[str] = None
    service_no: Optional[str] = None
    service_status: Optional[str] = None
    status_update_time: Optional[str] = None
    trace_id: Optional[str] = None
