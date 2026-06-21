#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BankSubAccountBaseInfoDTO(AlipayModel):
    account_no: Optional[str] = None
    account_no_4_credit_transfer: Optional[str] = None
    country_code: Optional[str] = None
    currency: Optional[str] = None
    global_account_name: Optional[str] = None
    global_bank_name: Optional[str] = None
    global_branch_name: Optional[str] = None
    global_sub_bank_name: Optional[str] = None
    local_account_name: Optional[str] = None
    local_bank_name: Optional[str] = None
    local_bank_name_4_transfer: Optional[str] = None
    local_branch_name: Optional[str] = None
    local_sub_bank_name: Optional[str] = None
    out_fin_inst_abbreviation: Optional[str] = None
    sub_account_no: Optional[str] = None
    treasury_biz_type: Optional[str] = None
    treasury_biz_type_name: Optional[str] = None
