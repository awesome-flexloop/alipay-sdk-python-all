#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccountInfoVO(AlipayModel):
    account_alias_name: Optional[str] = None
    account_name: Optional[str] = None
    account_nature: Optional[str] = None
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    account_user_id: Optional[str] = None
    inst_id: Optional[str] = None
    inst_name: Optional[str] = None
    out_inst_abbr: Optional[str] = None
    out_inst_name: Optional[str] = None
    parent_inst_id: Optional[str] = None
    sub_account_no: Optional[str] = None
    sub_account_type: Optional[str] = None
    tnt_inst_id: Optional[str] = None
