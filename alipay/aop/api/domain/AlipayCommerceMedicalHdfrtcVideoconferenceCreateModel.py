#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfrtcVideoconferenceCreateModel(AlipayModel):
    patient_id: Optional[str] = None
    scheduled_end_time: Optional[str] = None
    scheduled_start_time: Optional[str] = None
    source_id: Optional[str] = None
    source_type: Optional[str] = None
    space_id: Optional[str] = None
    user_id: Optional[str] = None
