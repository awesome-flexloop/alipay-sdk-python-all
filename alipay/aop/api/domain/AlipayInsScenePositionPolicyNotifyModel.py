#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsScenePositionPolicyNotifyModel(AlipayModel):
    device_serial_number: Optional[str] = None
    inst_id: Optional[str] = None
    out_user_id: Optional[str] = None
    partner_org_id: Optional[str] = None
    policy_no: Optional[str] = None
    prod_no: Optional[str] = None
