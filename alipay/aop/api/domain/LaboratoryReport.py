#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LaboratoryResultInfo import LaboratoryResultInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LaboratoryReport(AlipayModel):
    result_info_list: Optional[List[LaboratoryResultInfo]] = None
