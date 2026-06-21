#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssignFinanceDetail(AlipayModel):
    alipay_account: Optional[str] = None
    alipay_pid: Optional[str] = None
    apply_type_str: Optional[str] = None
    format_available_amount: Optional[str] = None
    format_benefit_amount: Optional[str] = None
    format_credit_amount: Optional[str] = None
    format_marketing_amount: Optional[str] = None
    format_principal_amount: Optional[str] = None
    principal_id: Optional[str] = None
    principal_name: Optional[str] = None
    remark: Optional[str] = None
    scene_code_str: Optional[str] = None
    time: Optional[str] = None
