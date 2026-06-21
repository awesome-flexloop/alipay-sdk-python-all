#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpAccountInfoVo(AlipayModel):
    account_inst_name: Optional[str] = None
    account_name: Optional[str] = None
    inst_branch_name: Optional[str] = None
    inst_location: Optional[str] = None
    sp_account_no: Optional[str] = None
