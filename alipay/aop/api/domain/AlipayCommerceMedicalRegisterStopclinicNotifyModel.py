#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalRegisterStopclinicNotifyModel(AlipayModel):
    date: Optional[str] = None
    hospital_id: Optional[str] = None
    nofity_type: Optional[str] = None
    platform_code: Optional[str] = None
    reason: Optional[str] = None
    register_id: Optional[str] = None
    type: Optional[str] = None
