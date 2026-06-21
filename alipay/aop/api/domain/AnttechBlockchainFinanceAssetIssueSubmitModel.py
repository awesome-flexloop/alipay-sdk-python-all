#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceAssetIssueSubmitModel(AlipayModel):
    asset_id: Optional[str] = None
    pub_key: Optional[str] = None
    sign_algorithm: Optional[str] = None
    sign_data: Optional[str] = None
    signature: Optional[str] = None
