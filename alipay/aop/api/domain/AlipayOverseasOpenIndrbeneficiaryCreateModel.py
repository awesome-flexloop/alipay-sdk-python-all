#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasOpenIndrbeneficiaryCreateModel(AlipayModel):
    business_partner: Optional[str] = None
    grayscale_type: Optional[str] = None
    partner_type: Optional[str] = None
    remark: Optional[str] = None
    request_id: Optional[str] = None
    scene_type: Optional[str] = None
    status: Optional[str] = None
    sub_type: Optional[str] = None
    valid_status: Optional[str] = None
