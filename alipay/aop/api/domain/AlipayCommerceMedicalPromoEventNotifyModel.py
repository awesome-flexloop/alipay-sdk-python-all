#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalPromoEventNotifyModel(AlipayModel):
    app_source: Optional[str] = None
    event_code: Optional[str] = None
    event_name: Optional[str] = None
    finish_time: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_uscc: Optional[str] = None
    open_id: Optional[str] = None
    service_name: Optional[str] = None
    user_id: Optional[str] = None
