#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PayContractBaseDTO import PayContractBaseDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettlePaycontractConfirmModel(AlipayModel):
    paycontractbasedto: Optional[PayContractBaseDTO] = None
