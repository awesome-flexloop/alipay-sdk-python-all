#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfrtcConferenceforadminQueryModel(AlipayModel):
    role: Optional[str] = None
    source_id: Optional[str] = None
    source_type: Optional[str] = None
    user_id: Optional[str] = None
