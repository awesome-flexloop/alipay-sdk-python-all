#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsCbddoctorStatusSyncModel(AlipayModel):
    inst_doctor_id: Optional[str] = None
    inst_id: Optional[str] = None
    operate: Optional[str] = None
