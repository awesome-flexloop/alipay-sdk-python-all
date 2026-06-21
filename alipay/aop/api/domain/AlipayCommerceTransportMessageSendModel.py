#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportMessageSendModel(AlipayModel):
    card_type: Optional[str] = None
    merchant_biz_time: Optional[str] = None
    notify_data: Optional[str] = None
    notify_time: Optional[str] = None
    notify_type: Optional[str] = None
    open_ids: Optional[str] = None
    user_ids: Optional[str] = None
