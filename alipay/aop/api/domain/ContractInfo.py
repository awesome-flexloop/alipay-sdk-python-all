#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContractFileInfo import ContractFileInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractInfo(AlipayModel):
    contract_amount: Optional[str] = None
    contract_file_infos: Optional[List[ContractFileInfo]] = None
    contract_name: Optional[str] = None
    contract_no: Optional[str] = None
    currency: Optional[str] = None
    parse_participant_infos: Optional[str] = None
    self_participant_infos: Optional[str] = None
