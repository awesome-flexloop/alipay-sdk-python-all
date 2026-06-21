#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContractInfo import ContractInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossContractManagementCreateModel(AlipayModel):
    biz_source: Optional[str] = None
    contract_batch_no: Optional[str] = None
    contract_info_list: Optional[List[ContractInfo]] = None
    process_instance_id: Optional[str] = None
    task_id: Optional[str] = None
