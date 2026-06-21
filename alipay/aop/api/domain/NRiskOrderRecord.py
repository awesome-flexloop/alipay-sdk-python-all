#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NRiskOrderRecord(AlipayModel):
    event_no: Optional[str] = None
    handler_id: Optional[str] = None
    handler_name: Optional[str] = None
    notes: Optional[str] = None
    order_no: Optional[str] = None
    process_photos: Optional[str] = None
    process_time: Optional[str] = None
    solution_name: Optional[str] = None
