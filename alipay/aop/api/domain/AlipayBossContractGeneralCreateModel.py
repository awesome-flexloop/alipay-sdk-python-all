#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContractStartInfoOpenApiVO import ContractStartInfoOpenApiVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossContractGeneralCreateModel(AlipayModel):
    biz_no: Optional[str] = None
    biz_source: Optional[str] = None
    contract_list: Optional[List[ContractStartInfoOpenApiVO]] = None
    start_type: Optional[str] = None
