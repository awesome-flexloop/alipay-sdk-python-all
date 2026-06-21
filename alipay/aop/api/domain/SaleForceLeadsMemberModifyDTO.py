#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SaleForceLeadsMemberModifyDTO(AlipayModel):
    leads_id: Optional[str] = None
    leads_member_id: Optional[str] = None
    new_member_role: Optional[str] = None
    new_member_work_no: Optional[str] = None
    work_no_update: Optional[str] = None
