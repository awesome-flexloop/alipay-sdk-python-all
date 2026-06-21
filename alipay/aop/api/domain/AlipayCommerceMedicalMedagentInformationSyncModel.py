#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMedagentInformationSyncModel(AlipayModel):
    alipay_id: Optional[str] = None
    content: Optional[str] = None
    data_id: Optional[str] = None
    data_type: Optional[str] = None
    doctor_id: Optional[str] = None
    open_id: Optional[str] = None
