#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CallRecordDetail(AlipayModel):
    call_duration: Optional[str] = None
    contact_status: Optional[str] = None
    intent_description: Optional[str] = None
    message_type: Optional[str] = None
    meter_num: Optional[str] = None
    meter_unit: Optional[str] = None
    mobile: Optional[str] = None
