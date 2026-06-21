#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotVoicePaystatusSendModel(AlipayModel):
    biz_tid: Optional[str] = None
    pay_status: Optional[str] = None
    smid: Optional[str] = None
    start_time: Optional[str] = None
