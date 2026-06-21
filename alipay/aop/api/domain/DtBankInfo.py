#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DtBankInstInfo import DtBankInstInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankInfo(AlipayModel):
    bank_inst_info_list: Optional[List[DtBankInstInfo]] = None
    card_bin_list: Optional[str] = None
