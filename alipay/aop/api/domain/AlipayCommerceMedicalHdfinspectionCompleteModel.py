#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ChceckReport import ChceckReport
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfinspectionCompleteModel(AlipayModel):
    biz_source: Optional[str] = None
    reports: Optional[List[ChceckReport]] = None
    reserve_code: Optional[str] = None
