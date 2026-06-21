#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalRegisterCancelorderNotifyModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    isv_code: Optional[str] = None
    number_no: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    platform_code: Optional[str] = None
    register_id: Optional[str] = None
