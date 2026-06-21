#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContractWorkflowUrlResult import ContractWorkflowUrlResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InterTradetContractOpenApiStartResult(AlipayModel):
    contract_workflow_urls: Optional[List[ContractWorkflowUrlResult]] = None
