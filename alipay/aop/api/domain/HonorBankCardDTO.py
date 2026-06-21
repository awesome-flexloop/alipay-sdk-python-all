#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorBankCardDTO(AlipayModel):
    bank_contract_id: Optional[str] = None
    inst_id: Optional[str] = None
    inst_name: Optional[str] = None
    show_card_no: Optional[str] = None
