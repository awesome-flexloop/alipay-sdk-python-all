#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceAssetRepaymentProveModel(AlipayModel):
    asset_package_id: Optional[str] = None
    biz_date: Optional[str] = None
    encode_type: Optional[str] = None
    prove_encoded_req: Optional[str] = None
    prove_encoded_res: Optional[str] = None
    repay_action: Optional[str] = None
    request_id: Optional[str] = None
