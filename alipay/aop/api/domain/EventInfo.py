#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EventInfo(AlipayModel):
    apdid_token: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    email: Optional[str] = None
    event_code: Optional[str] = None
    gmt_occur: Optional[str] = None
    mobile: Optional[str] = None
    order_id: Optional[str] = None
    platform: Optional[str] = None
    user_name: Optional[str] = None
