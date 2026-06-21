#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContrastResult import ContrastResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmtcaftscvLiteresultSyncModel(AlipayModel):
    contrast_result: Optional[List[ContrastResult]] = None
    result_type: Optional[str] = None
    transaction_id: Optional[str] = None
