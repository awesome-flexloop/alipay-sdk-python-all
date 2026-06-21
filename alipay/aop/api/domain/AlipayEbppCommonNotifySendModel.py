#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommonNotifySendModel(AlipayModel):
    bill_key: Optional[str] = None
    biz_type: Optional[str] = None
    charge_inst: Optional[str] = None
    extend_data: Optional[str] = None
    notify_type: Optional[str] = None
    open_id: Optional[str] = None
    sub_biz_type: Optional[str] = None
    user_id: Optional[str] = None
