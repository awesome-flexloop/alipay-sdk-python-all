#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContractAttachDTO import ContractAttachDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractQueryDTO(AlipayModel):
    bussiness_number: Optional[str] = None
    contract_attaches: Optional[List[ContractAttachDTO]] = None
    contract_code: Optional[str] = None
    contract_doc: Optional[ContractAttachDTO] = None
    contract_name: Optional[str] = None
    imprint_id: Optional[str] = None
    source_system_id: Optional[str] = None
    status: Optional[str] = None
    tenant: Optional[str] = None
