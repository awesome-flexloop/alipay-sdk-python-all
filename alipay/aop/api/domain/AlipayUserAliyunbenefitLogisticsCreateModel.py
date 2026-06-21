#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAliyunbenefitLogisticsCreateModel(AlipayModel):
    company_code: Optional[str] = None
    lm_order_id: Optional[str] = None
    logistics_status: Optional[str] = None
    mail_no: Optional[str] = None
    modified_time: Optional[str] = None
    open_id: Optional[str] = None
    order_status: Optional[str] = None
    user_id: Optional[str] = None
