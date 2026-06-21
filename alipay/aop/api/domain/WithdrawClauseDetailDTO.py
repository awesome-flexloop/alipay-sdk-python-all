#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.WithdrawPrincipalDTO import WithdrawPrincipalDTO
from alipay.aop.api.domain.WitnessPrincipalDTO import WitnessPrincipalDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WithdrawClauseDetailDTO(AlipayModel):
    amount: Optional[str] = None
    memo: Optional[str] = None
    trans_out_principal: Optional[WitnessPrincipalDTO] = None
    withdraw_principal: Optional[WithdrawPrincipalDTO] = None
