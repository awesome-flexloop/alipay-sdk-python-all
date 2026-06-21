#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CarInsuranceRenewalOrderInfo import CarInsuranceRenewalOrderInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarCarinsurancerenewalOrderSyncModel(AlipayModel):
    biz_status: Optional[str] = None
    car_insurance_renewal_order_info: Optional[CarInsuranceRenewalOrderInfo] = None
    occur_time: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_id: Optional[str] = None
    out_order_no: Optional[str] = None
    remark: Optional[str] = None
    source_channel: Optional[str] = None
    user_id: Optional[str] = None
