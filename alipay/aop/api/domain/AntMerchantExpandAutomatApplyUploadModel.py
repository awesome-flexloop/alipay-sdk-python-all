#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SmartAddressInfo import SmartAddressInfo
from alipay.aop.api.domain.SmartAutomatAssociate import SmartAutomatAssociate
from alipay.aop.api.domain.SmartAutomatScene import SmartAutomatScene
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandAutomatApplyUploadModel(AlipayModel):
    associate: Optional[SmartAutomatAssociate] = None
    delivery_address: Optional[SmartAddressInfo] = None
    machine_cooperation_type: Optional[str] = None
    machine_delivery_date: Optional[str] = None
    machine_name: Optional[str] = None
    machine_type: Optional[str] = None
    merchant_user_id: Optional[str] = None
    merchant_user_type: Optional[str] = None
    point_position: Optional[SmartAddressInfo] = None
    product_user_id: Optional[str] = None
    scene: Optional[SmartAutomatScene] = None
    terminal_id: Optional[str] = None
    trade_no: Optional[str] = None
