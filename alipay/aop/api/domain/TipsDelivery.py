#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TipsDelivery(AlipayModel):
    delivery_content: Optional[str] = None
    delivery_id: Optional[str] = None
    delivery_name: Optional[str] = None
    end_time: Optional[str] = None
    fail_reason: Optional[str] = None
    match_type: Optional[str] = None
    match_url: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
