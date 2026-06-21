#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotmbsVerificationeventSendModel(AlipayModel):
    event: Optional[str] = None
    event_params: Optional[str] = None
    flow_id: Optional[str] = None
    ftoken: Optional[str] = None
    request_id: Optional[str] = None
    sn: Optional[str] = None
