#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportOfflinepayVirtualcardSendModel(AlipayModel):
    action: Optional[str] = None
    balance: Optional[str] = None
    card_data: Optional[str] = None
    card_no: Optional[str] = None
    card_type: Optional[str] = None
    disabled: Optional[str] = None
    disabled_code: Optional[str] = None
    disabled_tips: Optional[str] = None
    ext_info: Optional[str] = None
    last_update_time: Optional[str] = None
    open_id: Optional[str] = None
    sub_action: Optional[str] = None
    trade_scene: Optional[str] = None
    user_id: Optional[str] = None
