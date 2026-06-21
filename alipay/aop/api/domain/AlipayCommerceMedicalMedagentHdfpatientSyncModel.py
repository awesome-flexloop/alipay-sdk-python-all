#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMedagentHdfpatientSyncModel(AlipayModel):
    aq_u_id: Optional[str] = None
    birth_day: Optional[str] = None
    name: Optional[str] = None
    patient_id: Optional[str] = None
    relation: Optional[str] = None
    sex: Optional[str] = None
