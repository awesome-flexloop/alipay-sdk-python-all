#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneInsureLinkAuthModel(AlipayModel):
    device_activation_time: Optional[str] = None
    device_serial_number: Optional[str] = None
    equipment_model: Optional[str] = None
    login_user_id: Optional[str] = None
    out_session_expiration: Optional[str] = None
    out_session_id: Optional[str] = None
    partner_org_id: Optional[str] = None
    prod_no: Optional[str] = None
    user_client: Optional[str] = None
