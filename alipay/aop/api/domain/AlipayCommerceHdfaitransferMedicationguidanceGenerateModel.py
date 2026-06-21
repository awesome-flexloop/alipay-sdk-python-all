#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GuidanceUseDrugItem import GuidanceUseDrugItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHdfaitransferMedicationguidanceGenerateModel(AlipayModel):
    age: Optional[str] = None
    allergic_history: Optional[str] = None
    condition_description: Optional[str] = None
    diagnosis: Optional[str] = None
    gestation_str: Optional[str] = None
    guidance_use_drug_list: Optional[List[GuidanceUseDrugItem]] = None
    need_same_time: Optional[str] = None
    precautions: Optional[str] = None
    recheck_str: Optional[str] = None
    sex: Optional[str] = None
    use_drug_warn_str: Optional[str] = None
    weight: Optional[str] = None
