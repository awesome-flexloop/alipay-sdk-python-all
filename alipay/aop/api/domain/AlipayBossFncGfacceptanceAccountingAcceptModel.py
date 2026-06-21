#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GFAOpenAPIAccountingAcceptance import GFAOpenAPIAccountingAcceptance
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfacceptanceAccountingAcceptModel(AlipayModel):
    accounting_acceptance: Optional[GFAOpenAPIAccountingAcceptance] = None
    principal_id: Optional[str] = None
