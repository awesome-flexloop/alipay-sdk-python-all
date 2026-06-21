#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlipaySolutionRecord import AlipaySolutionRecord
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantSolutionRecordQueryModel(AlipayModel):
    record_data: Optional[List[AlipaySolutionRecord]] = None
    solution_code: Optional[str] = None
