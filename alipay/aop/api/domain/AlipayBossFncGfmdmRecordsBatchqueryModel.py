#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FvPairList import FvPairList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfmdmRecordsBatchqueryModel(AlipayModel):
    conditions: Optional[List[FvPairList]] = None
    dicode: Optional[str] = None
