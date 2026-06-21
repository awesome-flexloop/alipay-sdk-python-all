#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContactRecord import ContactRecord
from alipay.aop.api.domain.OrderChangeInfoExtIstd import OrderChangeInfoExtIstd
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsWaybillIstdstatusSyncModel(AlipayModel):
    action_time: Optional[str] = None
    contact_records: Optional[List[ContactRecord]] = None
    desc: Optional[str] = None
    logistics_code: Optional[str] = None
    order_ext_istd: Optional[OrderChangeInfoExtIstd] = None
    order_no: Optional[str] = None
    out_order_no: Optional[str] = None
    reach_duration: Optional[str] = None
    rider_mobile_no: Optional[str] = None
    rider_name: Optional[str] = None
    shop_no: Optional[str] = None
    status: Optional[str] = None
    waybill_no: Optional[str] = None
