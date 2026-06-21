#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContractApprovalInfoVO import ContractApprovalInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractInfoVO(AlipayModel):
    approval_infos: Optional[List[ContractApprovalInfoVO]] = None
    contract_amount: Optional[str] = None
    contract_name: Optional[str] = None
    contract_no: Optional[str] = None
    currency: Optional[str] = None
    stats_type: Optional[str] = None
