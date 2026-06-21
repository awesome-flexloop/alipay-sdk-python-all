#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FinanceReceivableInfo import FinanceReceivableInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceAssetIssueApplyModel(AlipayModel):
    asset_type: Optional[str] = None
    receivable_info: Optional[FinanceReceivableInfo] = None
