#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EmployeeCardWalletInfoResDTO import EmployeeCardWalletInfoResDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EmployeeCardInfoResDTO(AlipayModel):
    employee_card_no: Optional[str] = None
    employee_card_wallet_info: Optional[EmployeeCardWalletInfoResDTO] = None
