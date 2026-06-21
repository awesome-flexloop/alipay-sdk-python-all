#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BankSubAccountBaseInfoDTO import BankSubAccountBaseInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubAccountAndBindDTO(AlipayModel):
    bank_sub_account_base_info_dto: Optional[BankSubAccountBaseInfoDTO] = None
    biz_unique_id: Optional[str] = None
    biz_unique_type: Optional[str] = None
    inst_id: Optional[str] = None
    ip_role_id: Optional[str] = None
