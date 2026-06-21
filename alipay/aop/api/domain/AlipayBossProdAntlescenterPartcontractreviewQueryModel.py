#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlescenterPartcontractreviewQueryModel(AlipayModel):
    audit_type: Optional[str] = None
    contract_no: Optional[str] = None
