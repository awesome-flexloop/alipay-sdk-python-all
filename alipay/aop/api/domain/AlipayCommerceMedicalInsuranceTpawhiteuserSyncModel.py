#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsuredInfo import InsuredInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceTpawhiteuserSyncModel(AlipayModel):
    data_encryption_type: Optional[str] = None
    entity_id: Optional[str] = None
    entity_type: Optional[str] = None
    ext_info: Optional[str] = None
    insured_list: Optional[List[InsuredInfo]] = None
    source: Optional[str] = None
