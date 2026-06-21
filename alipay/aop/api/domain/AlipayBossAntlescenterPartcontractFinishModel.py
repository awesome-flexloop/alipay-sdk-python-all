#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AntlescenterFileDTO import AntlescenterFileDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossAntlescenterPartcontractFinishModel(AlipayModel):
    contract_no: Optional[str] = None
    file_info: Optional[AntlescenterFileDTO] = None
    tenant: Optional[str] = None
