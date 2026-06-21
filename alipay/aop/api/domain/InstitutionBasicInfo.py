#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstitutionBasicInfo(AlipayModel):
    consult_mode: Optional[str] = None
    currency: Optional[str] = None
    effective: Optional[str] = None
    effective_end_date: Optional[str] = None
    effective_start_date: Optional[str] = None
    institution_desc: Optional[str] = None
    institution_id: Optional[str] = None
    institution_name: Optional[str] = None
    multi_employee_share_mode: Optional[str] = None
