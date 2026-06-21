#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GFAOpenAPIReverseBillAcceptance import GFAOpenAPIReverseBillAcceptance
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfacceptanceBillReverseModel(AlipayModel):
    open_id: Optional[str] = None
    principal_id: Optional[str] = None
    reverse_bill_acceptance: Optional[GFAOpenAPIReverseBillAcceptance] = None
