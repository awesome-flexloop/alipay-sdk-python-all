#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayQueryCardModelResult(AlipayModel):
    balance: Optional[str] = None
    card_data: Optional[str] = None
    card_no: Optional[str] = None
    card_status: Optional[str] = None
    card_type: Optional[str] = None
    ext_info: Optional[str] = None
    last_update_time: Optional[str] = None
    open_id: Optional[str] = None
    status_code: Optional[str] = None
    status_msg: Optional[str] = None
    user_auth_info: Optional[str] = None
    user_id: Optional[str] = None
