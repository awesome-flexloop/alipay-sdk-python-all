#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrganizationContractDTO(AlipayModel):
    contract_id: Optional[str] = None
    contract_no: Optional[str] = None
    contract_title: Optional[str] = None
    effective_time: Optional[str] = None
    id: Optional[str] = None
    ma_end_time: Optional[str] = None
    ma_start_time: Optional[str] = None
    org_id: Optional[str] = None
