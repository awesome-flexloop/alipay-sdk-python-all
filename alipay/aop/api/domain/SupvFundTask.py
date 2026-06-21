#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SupvFundTask(AlipayModel):
    fund_supv_task_id: Optional[str] = None
    status: Optional[str] = None
    supervised_desensitized_access_no: Optional[str] = None
    supervised_id_number: Optional[str] = None
    supervised_name: Optional[str] = None
    supervised_special_account_no: Optional[str] = None
    supv_agreement_no: Optional[str] = None
    supv_end: Optional[str] = None
    supv_start: Optional[str] = None
    supvervisor_id_number: Optional[str] = None
    supvervisor_name: Optional[str] = None
