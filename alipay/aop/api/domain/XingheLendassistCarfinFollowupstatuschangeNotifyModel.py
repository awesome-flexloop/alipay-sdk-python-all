#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CustomerServiceInfo import CustomerServiceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistCarfinFollowupstatuschangeNotifyModel(AlipayModel):
    apply_no: Optional[str] = None
    blocking_status: Optional[str] = None
    customer_service_info: Optional[CustomerServiceInfo] = None
    followup_res_list: Optional[str] = None
    followup_status: Optional[str] = None
    out_apply_no: Optional[str] = None
    status: Optional[str] = None
    vehicle_mortgage_expiry_date: Optional[str] = None
