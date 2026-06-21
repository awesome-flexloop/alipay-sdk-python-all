#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePropertyRiskdetectEventQueryModel(AlipayModel):
    device_id: Optional[str] = None
    end_time: Optional[str] = None
    event_code: Optional[str] = None
    event_id: Optional[str] = None
    out_device_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    start_time: Optional[str] = None
