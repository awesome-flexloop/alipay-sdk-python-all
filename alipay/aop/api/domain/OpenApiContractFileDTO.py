#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiSubContractFileDTO import OpenApiSubContractFileDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiContractFileDTO(AlipayModel):
    contract_name: Optional[str] = None
    contract_status: Optional[str] = None
    contract_type: Optional[str] = None
    matter_contract_code: Optional[str] = None
    num: Optional[str] = None
    sub_contract_file_results: Optional[List[OpenApiSubContractFileDTO]] = None
