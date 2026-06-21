#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConsultItem import ConsultItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDataMedicalSuwenConsultModel(AlipayModel):
    data_type: Optional[str] = None
    scene_code: Optional[str] = None
    search_list: Optional[List[ConsultItem]] = None
    target_list: Optional[List[ConsultItem]] = None
