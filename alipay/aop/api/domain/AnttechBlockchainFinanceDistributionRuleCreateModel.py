#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IncomeDistributionTransInInfo import IncomeDistributionTransInInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceDistributionRuleCreateModel(AlipayModel):
    distribution_pro_no: Optional[str] = None
    request_no: Optional[str] = None
    trans_in_info: Optional[List[IncomeDistributionTransInInfo]] = None
    trans_out_account_no: Optional[str] = None
    trans_out_account_type: Optional[str] = None
    trans_out_cert_no: Optional[str] = None
    trans_out_cert_type: Optional[str] = None
    trans_out_name: Optional[str] = None
