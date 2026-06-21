#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalYpzEventSendModel(AlipayModel):
    biz_data: Optional[str] = None
    biz_type: Optional[str] = None
    hospital_id: Optional[str] = None
    op_code: Optional[str] = None
    org_id: Optional[str] = None
    platform_code: Optional[str] = None
