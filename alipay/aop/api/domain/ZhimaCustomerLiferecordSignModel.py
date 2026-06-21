#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerLiferecordSignModel(AlipayModel):
    auth: Optional[str] = None
    biz_date: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    merchant_id: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
