#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalExchangeRedirectVerifyModel(AlipayModel):
    benefit_id: Optional[str] = None
    biz_no: Optional[str] = None
    channel: Optional[str] = None
    exchange_code: Optional[str] = None
    open_id: Optional[str] = None
    out_service_start_time: Optional[str] = None
    phone: Optional[str] = None
    renew: Optional[str] = None
    service_end_time: Optional[str] = None
    user_id: Optional[str] = None
