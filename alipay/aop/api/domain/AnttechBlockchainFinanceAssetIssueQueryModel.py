#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FinanceMemberInfo import FinanceMemberInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceAssetIssueQueryModel(AlipayModel):
    asset_id: Optional[str] = None
    core_business_info: Optional[FinanceMemberInfo] = None
