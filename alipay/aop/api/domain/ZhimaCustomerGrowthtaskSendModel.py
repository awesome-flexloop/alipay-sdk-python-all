#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerGrowthtaskSendModel(AlipayModel):
    biz_date: Optional[str] = None
    biz_inc_value: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    outer_id: Optional[str] = None
    push_record_id: Optional[str] = None
    user_id: Optional[str] = None
