#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiContractFileSaDTO import OpenApiContractFileSaDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdContractArchiveSaveModel(AlipayModel):
    contract_code: Optional[str] = None
    contract_files: Optional[List[OpenApiContractFileSaDTO]] = None
    tenant: Optional[str] = None
    voucher_id: Optional[str] = None
