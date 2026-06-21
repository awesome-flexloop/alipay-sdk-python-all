#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlipaySolutionFile import AlipaySolutionFile
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantSolutionBatchSubmitModel(AlipayModel):
    file_info: Optional[List[AlipaySolutionFile]] = None
    out_batch_no: Optional[str] = None
    scene_code: Optional[str] = None
    solution_code: Optional[str] = None
