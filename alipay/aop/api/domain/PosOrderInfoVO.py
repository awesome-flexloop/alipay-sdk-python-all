#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PosOrderDeviceInfoVO import PosOrderDeviceInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosOrderInfoVO(AlipayModel):
    device_amount: Optional[str] = None
    isv_name: Optional[str] = None
    isv_pid: Optional[str] = None
    machine_infos: Optional[List[PosOrderDeviceInfoVO]] = None
    merchant_mobile: Optional[str] = None
    merchant_name: Optional[str] = None
    order_amt: Optional[str] = None
    order_channel: Optional[str] = None
    order_no: Optional[str] = None
    seller_id: Optional[str] = None
    seller_name: Optional[str] = None
    taobao_login_id: Optional[str] = None
