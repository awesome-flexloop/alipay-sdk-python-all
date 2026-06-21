#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreateCustomerChannelAccountRequest(AlipayModel):
    channel: Optional[str] = None
    channel_uid: Optional[str] = None
    cid: Optional[str] = None
    operator: Optional[str] = None
