#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalSmsMessageSendModel(AlipayModel):
    agent_id: Optional[str] = None
    channel: Optional[str] = None
    out_order_no: Optional[str] = None
    phone_number: Optional[str] = None
    template: Optional[str] = None
    template_param: Optional[str] = None
