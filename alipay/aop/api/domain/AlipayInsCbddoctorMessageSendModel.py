#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CBDMessageBody import CBDMessageBody
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsCbddoctorMessageSendModel(AlipayModel):
    client_msg_id: Optional[str] = None
    message: Optional[CBDMessageBody] = None
    service_order_id: Optional[str] = None
