#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeServiceSignModel(AlipayModel):
    access_channel: Optional[str] = None
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    biz_type: Optional[str] = None
    external_logon_id: Optional[str] = None
    external_user_id: Optional[str] = None
    sub_biz_type: Optional[str] = None
