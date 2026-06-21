#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubAccountBaseInfo(AlipayModel):
    account_no: Optional[str] = None
    out_fin_inst_abbreviation: Optional[str] = None
    sub_account_no: Optional[str] = None
