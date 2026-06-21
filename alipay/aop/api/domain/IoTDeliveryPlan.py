#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IotDeliveryBaseInfo import IotDeliveryBaseInfo
from alipay.aop.api.domain.IotDeliveryPlayConfig import IotDeliveryPlayConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IoTDeliveryPlan(AlipayModel):
    delivery_base_info: Optional[IotDeliveryBaseInfo] = None
    delivery_booth_code: Optional[str] = None
    delivery_error_msg: Optional[str] = None
    delivery_id: Optional[str] = None
    delivery_play_config: Optional[IotDeliveryPlayConfig] = None
    delivery_status: Optional[str] = None
    out_biz_no: Optional[str] = None
