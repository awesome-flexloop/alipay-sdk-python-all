#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalGuideTab import MedicalGuideTab
from alipay.aop.api.domain.SymptomPartInfo import SymptomPartInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalGuideCardData(AlipayModel):
    manual_input: Optional[str] = None
    options: Optional[str] = None
    options_choice_type: Optional[str] = None
    refresh: Optional[str] = None
    special_options: Optional[str] = None
    symptom_part_infos: Optional[List[SymptomPartInfo]] = None
    tabs: Optional[List[MedicalGuideTab]] = None
