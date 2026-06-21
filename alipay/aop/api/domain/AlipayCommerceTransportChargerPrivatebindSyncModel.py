#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PrivateChargingEquipment import PrivateChargingEquipment
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportChargerPrivatebindSyncModel(AlipayModel):
    bind_status: Optional[str] = None
    equipment_info: Optional[PrivateChargingEquipment] = None
    open_id: Optional[str] = None
    operate_time: Optional[str] = None
    operator_uid: Optional[str] = None
    phone_num: Optional[str] = None
    user_id: Optional[str] = None
