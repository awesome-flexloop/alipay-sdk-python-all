#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHotelLockerAuthSyncModel(AlipayModel):
    auth_id: Optional[str] = None
    device_id: Optional[str] = None
    device_isv_code: Optional[str] = None
    device_sn: Optional[str] = None
    effective: Optional[str] = None
    end_time: Optional[str] = None
    operators_code: Optional[str] = None
    org_group_code: Optional[str] = None
    start_time: Optional[str] = None
    user_relate_id: Optional[str] = None
    user_relate_type: Optional[str] = None
