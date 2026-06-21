#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeductionDataSyncRequest import DeductionDataSyncRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardDeductionSyncModel(AlipayModel):
    batch_id: Optional[str] = None
    deduction_data_list: Optional[List[DeductionDataSyncRequest]] = None
    sync_type: Optional[str] = None
