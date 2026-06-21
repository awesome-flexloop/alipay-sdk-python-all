#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GateDeviceInfo import GateDeviceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePropertyAcardTaskApplyModel(AlipayModel):
    action_type: Optional[str] = None
    auth_devices: Optional[List[GateDeviceInfo]] = None
    card_no: Optional[str] = None
    card_template_code: Optional[str] = None
    forbid_devices: Optional[List[GateDeviceInfo]] = None
    open_id: Optional[str] = None
    out_biz_id: Optional[str] = None
    transparent_data: Optional[str] = None
    user_id: Optional[str] = None
