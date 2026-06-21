#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CheckDetails import CheckDetails
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandAssetinfoCheckSyncModel(AlipayModel):
    batch_no: Optional[str] = None
    check_details: Optional[List[CheckDetails]] = None
    check_phase: Optional[str] = None
    check_status: Optional[str] = None
    supplier_id: Optional[str] = None
    type: Optional[str] = None
