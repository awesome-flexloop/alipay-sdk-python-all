#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsuClaimRecordVo import InsuClaimRecordVo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtHrcominsuInsuclaimOfflineSyncModel(AlipayModel):
    data_key: Optional[str] = None
    insu_claim_vos: Optional[List[InsuClaimRecordVo]] = None
