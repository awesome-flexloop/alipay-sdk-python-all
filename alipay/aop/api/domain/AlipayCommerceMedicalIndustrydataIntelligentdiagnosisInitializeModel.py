#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataIntelligentdiagnosisInitializeModel(AlipayModel):
    age: Optional[str] = None
    gender: Optional[str] = None
    open_id: Optional[str] = None
    outer_user_no: Optional[str] = None
    outer_user_type: Optional[str] = None
    refresh: Optional[str] = None
    source_type: Optional[str] = None
