#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ContractSignatory import ContractSignatory
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanHousemortgageRealtychainNotifyModel(AlipayModel):
    contract_signatory: Optional[ContractSignatory] = None
    fail_code: Optional[str] = None
    out_no: Optional[str] = None
    rcp_flow: Optional[str] = None
    rcp_no: Optional[str] = None
    scene: Optional[str] = None
