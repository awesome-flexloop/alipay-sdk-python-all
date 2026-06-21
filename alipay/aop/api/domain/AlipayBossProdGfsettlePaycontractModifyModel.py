#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PayContractDTO import PayContractDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdGfsettlePaycontractModifyModel(AlipayModel):
    paycontract: Optional[PayContractDTO] = None
