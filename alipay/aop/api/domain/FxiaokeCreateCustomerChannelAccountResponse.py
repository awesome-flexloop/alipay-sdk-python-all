#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FxiaokeCreateCustomerChannelAccountResponse(AlipayModel):
    channel: Optional[str] = None
    channel_uid: Optional[str] = None
    cid: Optional[str] = None
    id: Optional[str] = None
