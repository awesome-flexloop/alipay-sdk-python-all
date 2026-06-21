#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryInfo import DeliveryInfo
from alipay.aop.api.domain.DeviceApplyTemplate import DeviceApplyTemplate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIsvDeviceCreateModel(AlipayModel):
    biz_type: Optional[str] = None
    channel_isv_pid: Optional[str] = None
    delivery_info: Optional[DeliveryInfo] = None
    device_list: Optional[List[DeviceApplyTemplate]] = None
    operator_contact: Optional[str] = None
    operator_name: Optional[str] = None
    pid: Optional[str] = None
    reason: Optional[str] = None
    shop_id: Optional[str] = None
    usage_detail: Optional[str] = None
    usage_type: Optional[str] = None
