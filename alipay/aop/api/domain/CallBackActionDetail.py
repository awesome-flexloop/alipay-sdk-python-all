#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CallBackMessageDetail import CallBackMessageDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CallBackActionDetail(AlipayModel):
    action_driver_code: Optional[str] = None
    call_back_time: Optional[str] = None
    message_detail: Optional[CallBackMessageDetail] = None
    message_type: Optional[str] = None
