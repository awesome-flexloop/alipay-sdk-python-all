#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsExpressOrderQueryModel(AlipayModel):
    check_phone_no: Optional[str] = None
    expire_time: Optional[str] = None
    logistics_code: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
    waybill_no: Optional[str] = None
