#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntPcinstpromoPcinstpromoActivityorderQueryModel(AlipayModel):
    activity_id: Optional[str] = None
    activity_order_id: Optional[str] = None
    logon_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    phone_id: Optional[str] = None
    user_id: Optional[str] = None
