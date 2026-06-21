#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentCommercialInteractivecoreGiftpullSendModel(AlipayModel):
    biz_token: Optional[str] = None
    msg_id: Optional[str] = None
    query_start_time: Optional[str] = None
    ts: Optional[str] = None
