#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CarfinCourier import CarfinCourier
from alipay.aop.api.domain.CarfinExpressFile import CarfinExpressFile
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistCarfinExpressstatusNotifyModel(AlipayModel):
    alert_reason: Optional[str] = None
    courier_info: Optional[CarfinCourier] = None
    estimated_delivery_date: Optional[str] = None
    express_no: Optional[str] = None
    file_list: Optional[List[CarfinExpressFile]] = None
    notify_type: Optional[str] = None
    out_express_no: Optional[str] = None
    status: Optional[str] = None
